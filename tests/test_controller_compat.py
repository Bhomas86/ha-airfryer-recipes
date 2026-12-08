from types import SimpleNamespace as NS
import unittest
from unittest.mock import AsyncMock, Mock

from custom_components.airfryer_recipes.controller_compat import (version_supported, version_key, service_compatible,
                               single_reason, multi_reason, transport_compatible, single_request)


def registry(schema=lambda data: data):
    service = NS(schema=schema, supports_response=NS(name="ONLY"))
    return NS(services=NS(has_service=Mock(return_value=True),
        async_services_for_domain=lambda _: {"faehigkeiten": service, "programm_senden": service},
        async_call=AsyncMock()))


class Transport:
    account_id = _account_id = "dummy"
    base_url = "https://example.invalid"
    _lang = _current_region = _time_zone = _country_code = "dummy"
    _token = None

    async def bypass_v2(self, device, method, data=None, *, retry=True):
        raise AssertionError("must not execute")

    async def _once(self, callback):
        raise AssertionError("must not execute")

    @staticmethod
    def _unwrap(result, method):
        raise AssertionError("must not execute")

    _ensure_login = AsyncMock()
    _trace = Mock()
    _post = AsyncMock()


class CompatibilityTests(unittest.TestCase):
    def test_minimum_and_no_upper_bound(self):
        for value in ("1.0.3-beta.3", "1.0.3b3", "1.0.3", "1.0.4-beta.2", "1.0.6", "1.0.7", "1.1.0-rc.1", "2.0.0-beta.1", "12.0.0", "v12.0.0+build.2"):
            self.assertTrue(version_supported(value), value)
        for value in ("1.0.3", "1.0.4-beta.1", "1.0.6", "1.0.7", "2.0.0b1", "100.0.0"):
            self.assertTrue(version_supported(value, multi=True), value)
        for value in ("1.0.2", "1.0.3-beta.2", "future", "", None, True, "1.0.6 token"):
            self.assertFalse(version_supported(value), value)
        self.assertFalse(version_supported("1.0.3-beta.3", multi=True))
        self.assertIsNone(version_key("1.0.6\nsecret"))

    def test_schema_checks_are_read_only(self):
        hass = registry()
        self.assertIsNone(single_reason(hass, "2.0.0", "device"))
        hass.services.async_call.assert_not_called()
        hass.services.has_service.return_value = False
        self.assertEqual(single_reason(hass, "2.0.0", "device"), "adapter_service")
        hass.services.async_call.assert_not_called()

    def test_schema_rejects_removed_or_modified_safety_options(self):
        data = single_request("device", 1, "airfry", 170, 1)
        for schema in (lambda d: {k: v for k, v in d.items() if k != "einmal"},
                       lambda d: {**d, "streng": False}, lambda d: {**d, "einmal": 1},
                       lambda d: {**d, "variante": "other"}, lambda d: {**d, "start": True}, lambda d: None):
            self.assertFalse(service_compatible(registry(schema), "programm_senden", data))
        hass = registry(); hass.services.async_services_for_domain = lambda _: {
            "programm_senden": NS(schema=lambda d: d, supports_response=NS(name="NONE"))}
        self.assertFalse(service_compatible(hass, "programm_senden", data))

    def test_transport_signature_read_only_and_missing_or_changed_contract(self):
        hass = registry(); api = Transport(); runtime = NS(api=api, async_refresh=AsyncMock())
        self.assertIsNone(multi_reason(hass, "2.0.0", "device", runtime))
        self.assertTrue(transport_compatible(api))
        api._post.assert_not_called(); api._ensure_login.assert_not_called()
        runtime.async_refresh.assert_not_called(); hass.services.async_call.assert_not_called()
        class Changed(Transport):
            async def bypass_v2(self, device, method, data):
                pass
        self.assertFalse(transport_compatible(Changed()))
        self.assertEqual(multi_reason(hass, "2.0.0", "device", NS(api=Changed(), async_refresh=AsyncMock())), "adapter_data")
        self.assertFalse(transport_compatible(NS()))

if __name__ == "__main__":
    unittest.main()
