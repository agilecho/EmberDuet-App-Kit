-- SPDX-License-Identifier: Apache-2.0
-- EmberDuet product Lua v1. The two actions flip the current card or advance.

local cards = {
    {word = 'TRACE', meaning = 'FOLLOW A TRAIL'},
    {word = 'MEND', meaning = 'FIX A TEAR'},
    {word = 'GLIDE', meaning = 'MOVE SMOOTHLY'},
}

local index = 1
local showing_meaning = false

local function draw()
    local card = cards[index]
    local title = showing_meaning and card.word or 'FLASHCARDS'
    local value = showing_meaning and card.meaning or card.word
    local side = showing_meaning and 'MEANING' or 'WORD'
    local status = string.format('%s %d OF %d', side, index, #cards)
    local flip_label = showing_meaning and 'SHOW WORD' or 'SHOW MEANING'
    local next_label = index == #cards and 'FIRST CARD' or 'NEXT CARD'
    app.ui(title, value, status, index * 1000 // #cards, flip_label, next_label)
end

local function action(id)
    if id == 'primary' then
        showing_meaning = not showing_meaning
    elseif id == 'secondary' then
        index = index % #cards + 1
        showing_meaning = false
    end
    draw()
end

return {tick = draw, action = action}
