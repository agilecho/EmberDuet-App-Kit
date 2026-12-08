-- SPDX-License-Identifier: Apache-2.0
-- EmberDuet product Lua v1. The two actions increment or reset a count.

local limit = 10
local count = 0
local saved = app.state_get()
if saved then
    local restored = tonumber(string.match(saved, '^COUNT1 ([0-9]+)$'))
    if restored and restored <= limit then
        count = restored
    end
end

local function draw()
    local status = count == limit and 'LIMIT' or 'READY'
    app.ui('APP COUNTER', string.format('%d', count), status,
        count * 100, 'ADD', 'RESET')
end

local function action(id)
    if id == 'primary' then
        count = math.min(count + 1, limit)
    elseif id == 'secondary' then
        count = 0
    end
    draw()
end

local function save()
    app.state_put(string.format('COUNT1 %d', count))
end

return {tick = draw, action = action, save = save}
