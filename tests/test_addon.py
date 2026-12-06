from pathlib import Path
import unittest

from lupa.lua51 import LuaRuntime

ROOT = Path(__file__).resolve().parents[1]


class ChecklistTests(unittest.TestCase):
    def setUp(self):
        self.lua = LuaRuntime(unpack_returned_tuples=True)
        self.lua.execute("""
            WOW_PROJECT_CAMELOT = 18
            WOW_PROJECT_ID = 18
            interfaceVersion = 16001
            function GetBuildInfo() return "1.60.1", "test", "", interfaceVersion end
            SlashCmdList = {}
            Enum = { AddOnEnableState = { None = 0, Some = 1, All = 2 } }
            messages = {}
            DEFAULT_CHAT_FRAME = {
                AddMessage = function(_, text) table.insert(messages, text) end
            }
            present = true
            enabled = 2
            enableQueries = 0
            function UnitName(unit)
                assert(unit == "player")
                return "ChecklistTester", "TestRealm"
            end
            C_AddOns = {
                DoesAddOnExist = function(name)
                    assert(name == "Grudgekeeper", "Use the folder, not the title")
                    return present
                end,
                GetAddOnEnableState = function(...)
                    assert(select("#", ...) == 2, "Pass only documented arguments")
                    local name, character = ...
                    assert(name == "Grudgekeeper")
                    assert(character == "ChecklistTester", "Check this character")
                    enableQueries = enableQueries + 1
                    return enabled
                end,
            }
        """)

    def load_addon(self):
        # Exercise the actual TOC loading order, not a separate test implementation.
        toc = (ROOT / "DoctorsOrders" / "DoctorsOrders.toc").read_text()
        for line in toc.splitlines():
            if line.strip() and not line.startswith("#"):
                self.lua.execute((ROOT / "DoctorsOrders" / line).read_text())

    def checklist(self):
        self.lua.execute('messages = {}; SlashCmdList["DOCTORSORDERS"]("")')
        return "\n".join(self.lua.globals().messages.values())

    def test_missing_addon_does_not_prevent_checklist_loading(self):
        self.lua.execute("present = false")
        self.load_addon()
        output = self.checklist()
        self.assertIn("[ ] Grudgekeeper: missing", output)
        self.assertIn("Install Grudgekeeper outside the game", output)
        self.assertIn("Why: world PvP scores", output)
        self.assertEqual(self.lua.globals().enableQueries, 0)
        toc = (ROOT / "DoctorsOrders" / "DoctorsOrders.toc").read_text()
        self.assertNotRegex(toc, r"(?im)^##\s*(?:RequiredDeps|Dependencies|RequiredDep)\s*:")

    def test_disabled_for_current_character(self):
        self.lua.execute("enabled = 0")
        self.load_addon()
        output = self.checklist()
        self.assertIn("[ ] Grudgekeeper: disabled", output)
        self.assertIn("this character", output)
        self.assertIn("/reload", output)
        self.assertEqual(self.lua.globals().enableQueries, 1)

    def test_installed_is_not_claimed_to_be_loaded_or_healthy(self):
        self.load_addon()
        output = self.checklist()
        self.assertIn("[x] Grudgekeeper: installed", output)
        self.assertIn("/grudge", output)
        self.assertIn("Why:", output)
        self.assertNotIn("loaded", output)

    def test_each_invocation_refreshes_the_state(self):
        self.load_addon()
        self.assertIn("installed", self.checklist())
        self.lua.execute("enabled = 0")
        self.assertIn("disabled", self.checklist())
        self.lua.execute("present = false")
        self.assertIn("missing", self.checklist())

    def test_slash_commands_are_registered(self):
        self.load_addon()
        self.assertEqual(self.lua.globals().SLASH_DOCTORSORDERS1, "/doctorsorders")
        self.assertEqual(self.lua.globals().SLASH_DOCTORSORDERS2, "/docorders")
        self.assertIn("Doctor's Orders", self.checklist())

    def test_later_forever_patch_registers_and_prints_checklist(self):
        self.lua.execute("interfaceVersion = 16002")
        self.load_addon()
        self.assertEqual(self.lua.globals().SLASH_DOCTORSORDERS1, "/doctorsorders")
        self.assertIn("[x] Grudgekeeper: installed", self.checklist())

    def test_other_clients_do_not_register_or_query_addons(self):
        for setup in (
            "WOW_PROJECT_ID = 1",
            "WOW_PROJECT_CAMELOT = nil",
            "WOW_PROJECT_ID = 1; interfaceVersion = 120105",
            "WOW_PROJECT_ID = 2; interfaceVersion = 16002",
        ):
            with self.subTest(setup=setup):
                self.setUp()
                self.lua.execute(setup + "; C_AddOns = nil")
                self.load_addon()
                self.assertIsNone(self.lua.globals().SlashCmdList["DOCTORSORDERS"])


if __name__ == "__main__":
    unittest.main()
