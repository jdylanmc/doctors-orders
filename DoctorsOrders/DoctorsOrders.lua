if not WOW_PROJECT_CAMELOT or WOW_PROJECT_ID ~= WOW_PROJECT_CAMELOT
    or select(4, GetBuildInfo()) ~= 16001 then
    return
end

local function PrintChecklist()
    local status, action
    local character = UnitName("player")
    if not C_AddOns.DoesAddOnExist("Grudgekeeper") then
        status = "[ ] Grudgekeeper: missing"
        action = "Install Grudgekeeper outside the game, then restart WoW."
    elseif C_AddOns.GetAddOnEnableState("Grudgekeeper", character)
        == Enum.AddOnEnableState.None then
        status = "[ ] Grudgekeeper: disabled"
        action = "Enable Grudgekeeper for this character in AddOns, then /reload."
    else
        status = "[x] Grudgekeeper: installed"
        action = "Installed and enabled. Open its ledger with /grudge."
    end

    DEFAULT_CHAT_FRAME:AddMessage("Doctor's Orders - WoW Forever")
    DEFAULT_CHAT_FRAME:AddMessage(status)
    DEFAULT_CHAT_FRAME:AddMessage("Why: world PvP scores, a guild leaderboard and bounties.")
    DEFAULT_CHAT_FRAME:AddMessage(action)
end

SLASH_DOCTORSORDERS1 = "/doctorsorders"
SLASH_DOCTORSORDERS2 = "/docorders"
SlashCmdList["DOCTORSORDERS"] = PrintChecklist
