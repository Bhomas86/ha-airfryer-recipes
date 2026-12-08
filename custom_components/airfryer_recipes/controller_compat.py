"""Forward-compatible controller admission, not hardware certification.

All checks are read-only; a version is never sufficient to authorize a write.
"""
from collections.abc import Mapping
from inspect import signature
import re

UPSTREAM = "airfryer_control"
_VERSION = re.compile(
    r"v?(\d{1,9})\.(\d{1,9})\.(\d{1,9})"
    r"(?:[-.]?(dev|alpha|a|beta|b|rc|pre|preview)[.-]?(\d{0,9}))?"
    r"(?:\+[A-Za-z0-9.-]{1,24})?", re.ASCII | re.IGNORECASE,
)
_STAGE = {"dev": 0, "alpha": 1, "a": 1, "beta": 2, "b": 2,
          "rc": 3, "pre": 3, "preview": 3, "": 4}
SINGLE_MIN = (1, 0, 3, 2, 3)
MULTI_MIN = (1, 0, 3, 4, 0)


def version_key(value):
    if not isinstance(value, str) or len(value) > 64:
        return None
    match = _VERSION.fullmatch(value)
    if match is None:
        return None
    major, minor, patch, stage, number = match.groups()
    return (int(major), int(minor), int(patch), _STAGE[(stage or "").lower()], int(number or 0))


def version_supported(value, *, multi=False):
    key = version_key(value)
    return key is not None and key >= (MULTI_MIN if multi else SINGLE_MIN)


async def installed_version(hass):
    try:
        from homeassistant.loader import async_get_integration
        version = (await async_get_integration(hass, UPSTREAM)).version
        return version if version_key(version) is not None else None
    except Exception:
        return None


def single_request(device_id, zone, program, temperature, minutes):
    return {"geraet": device_id, "zone": zone, "programm": program,
            "temperatur": temperature, "minuten": minutes, "variante": "multi_app",
            "einmal": True, "streng": True, "bestaetigen": False}


def service_compatible(hass, name, data):
    """Validate the exact request against HA's registered schema, without calling it."""
    try:
        services = hass.services
        if not services.has_service(UPSTREAM, name):
            return False
        domain_services = getattr(services, "async_services_for_domain", None)
        registered = (domain_services(UPSTREAM) if callable(domain_services)
                      else services.async_services().get(UPSTREAM, {}))
        service = registered[name]
        if getattr(service.supports_response, "name", None) not in ("ONLY", "OPTIONAL"):
            return False
        if not callable(service.schema):
            return False
        validated = service.schema(dict(data))
        return isinstance(validated, Mapping) and set(validated) == set(data) and all(
            key in validated and type(validated[key]) is type(value) and validated[key] == value
            for key, value in data.items()
        )
    except Exception:
        return False


def single_reason(hass, version, device_id, zone=1, program="airfry", temperature=170, minutes=1):
    if not version_supported(version):
        return "adapter_version"
    if not service_compatible(hass, "faehigkeiten", {"geraet": device_id}):
        return "adapter_service"
    if not service_compatible(hass, "programm_senden", single_request(device_id, zone, program, temperature, minutes)):
        return "adapter_service"
    return None


def transport_compatible(api):
    """Check the narrow private transport shape; the final guard checks every payload.

    This cannot prove the behavior of arbitrary future controller implementations.
    No transport method is executed by this check.
    """
    try:
        if not all(isinstance(getattr(api, name), str) and getattr(api, name)
                   for name in ("account_id", "_account_id", "base_url", "_lang",
                                "_current_region", "_time_zone", "_country_code")):
            return False
        if api.account_id != api._account_id or not api.base_url.startswith("https://"):
            return False
        if api._token is not None and not isinstance(api._token, str):
            return False
        for fn, args, kwargs in (
            (type(api).bypass_v2, (None, {}, "startMultiCook", {}), {"retry": False}),
            (type(api)._once, (None, None), {}),
            (type(api)._unwrap, ({}, "startMultiCook"), {}),
            (api._ensure_login, (), {}), (api._trace, (), {}),
            (api._post, ("https://example.invalid", {}), {}),
        ):
            signature(fn).bind(*args, **kwargs)
        return True
    except Exception:
        return False


def multi_reason(hass, version, device_id, runtime):
    if not version_supported(version, multi=True):
        return "adapter_version"
    if not service_compatible(hass, "faehigkeiten", {"geraet": device_id}):
        return "adapter_service"
    try:
        signature(runtime.async_refresh).bind()
        if transport_compatible(runtime.api):
            return None
    except Exception:
        pass
    return "adapter_data"
