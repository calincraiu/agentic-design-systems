# Theme cards: Session 4's twelve problems

Each pair builds for one of these clients. The number is the one rolled on the draw slide. The cards give no limits and no data: choosing the limit, with a reason, and finding or making the numbers is part of the work. Copy your whole card into the chat when you start.

## 1. Salvage frame

### The client
A community woodshop that runs a timber reuse yard.

### In their words
> We have a yard full of old joists and beams from strip-outs. Can you design us a small pavilion frame that uses as much of it as possible, without buying new timber?

### What they decide
Which frame to build, and whether to buy any new timber at all.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- How much of the frame comes from reclaimed stock
- Offcut waste: timber cut off and thrown away
- How many new pieces must be bought
- How many different lengths the builders must cut

### Where numbers could come from
An inventory of the yard (lengths and sections) that you make up and mark made-up, or one you find from a reuse platform. The frame's sizes come from the design tool.

### Could use
regs/ for a span table of timber sizes, if you find one you trust.

## 2. Student rooms

### The client
A university's housing office, converting one floor of an office building.

### In their words
> We need as many study bedrooms as we can fit on this floor, but every room needs a window, and we can't have dark corridors miles long.

### What they decide
The room mix, and whether a shared kitchen per cluster is worth losing rooms for.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Bedrooms on the floor
- Share of rooms with a window
- Longest walk from a room to a stair
- Shared space per student

### Where numbers could come from
The floor plate's size and window spacing, from the request. Room sizes from a design guide you find, or a made-up list.

### Could use
regs/ for a student housing design guide or a fire escape distance rule.

## 3. Roof split

### The client
A housing co-op with a flat roof to share between solar panels and a garden.

### In their words
> Half of us want solar panels to cut the common electricity bill, half want a roof garden. Show us how we could split the roof.

### What they decide
How much roof goes to panels and how much to garden.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Electricity from the panels in a year (kWh)
- Share of the common areas' electricity it covers
- Garden area
- Cost of the panels

### Where numbers could come from
PVGIS, the European Commission's free solar calculator: its API gives a year's yield for a place and panel tilt, with no key. The co-op's electricity use, from the request or a made-up figure.

### Could use
render.py, to show the residents the roof.

## 4. Street trees

### The client
A borough council's tree officer, planting one street.

### In their words
> We want more shade on this street by 2035. Where can trees go, which kinds, and how much shade will we actually get?

### What they decide
Species and spacing, within this year's budget.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Canopy cover of the street at maturity (%)
- Trees planted
- Cost
- Clearance from doors, lamps and crossings

### Where numbers could come from
The street's length and width, and its doors and crossings: OpenStreetMap through its free Overpass API (often busy: measure by hand from a map if it doesn't answer). Canopy sizes and costs: a nursery's list you find, or a made-up one.

### Could use
regs/ for a council's street tree spacing guidance.

## 5. Step-free entrance

### The client
A local library whose front door is up five steps.

### In their words
> Anyone should be able to come in through the front door. We'd rather not lose the front garden, and we have a small budget.

### What they decide
Ramp, platform lift, or a re-graded path, and where it goes.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Length and footprint of the ramp
- Number of landings
- Garden area lost
- Cost

### Where numbers could come from
The level difference and the garden's size, from the request. The ramp rules (gradient, landings, widths) from your country's accessibility guidance, found and put in regs/.

### Could use
regs/ (strongly suggested: the rules decide this one). The tool-spec kit's stair_check is a good example of a rule-checking tool.

## 6. Classroom light

### The client
A primary school head, planning a two-classroom extension.

### In their words
> The old classrooms are gloomy. I want the new ones bright, but not so hot that the children can't concentrate in June.

### What they decide
Window sizes and which side the classrooms face.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Window area as a share of floor area
- Average daylight factor (a simple formula exists)
- Hours above 26 °C in a typical June (from weather data)
- Heat gain through the windows

### Where numbers could come from
Room sizes from the request. Weather: Open-Meteo's free historical weather API, no key. The daylight formula from a guide you find.

### Could use
regs/ for a school building guideline on daylight or overheating.

## 7. Bike room

### The client
A building manager turning a basement store into bike parking.

### In their words
> Residents keep bikes in the corridors. How many can we park downstairs, including a few cargo bikes, and can people actually get them in and out?

### What they decide
The layout, and how many cargo bike spaces.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Bike spaces
- Cargo bike spaces
- Narrowest aisle
- Share of spaces reachable without lifting a bike

### Where numbers could come from
The room's size, door and columns, from the request. Rack sizes and aisle widths from a cycle parking guide you find.

### Could use
regs/ for a cycle parking standard.

## 8. Facade panels

### The client
A fabricator who cuts cladding panels from standard sheets.

### In their words
> The architect wants a lively facade, we want to waste less metal. Find panel layouts we'd both accept.

### What they decide
The panel layout, and how many different panel sizes the shop will make.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Offcut waste from the sheets (%)
- Different panel sizes
- Panels needed
- How varied the facade looks (a number you define)

### Where numbers could come from
The facade's size and openings, from the request. Standard sheet sizes from a supplier's catalogue you find.

### Could use
render.py, to compare how lively the options look.

## 9. Hall seating

### The client
The manager of an events hall that seats people in rows.

### In their words
> We want more seats for the big shows, but nobody can be further from an exit than the rules allow.

### What they decide
The seating layout for the big shows.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Seats
- Longest walk from a seat to an exit
- Seats per row between aisles
- Seats with a clear view of the stage

### Where numbers could come from
The hall's size and exits, from the request. Escape distances and row rules from your fire code, found and put in regs/.

### Could use
regs/ (strongly suggested: the rules decide this one).

## 10. Shade pavilion

### The client
A parks department planning shade for a playground.

### In their words
> Summer afternoons are too hot on the playground. We want shade where the parents sit and where the children play, in the hottest weeks.

### What they decide
The pavilion's shape and where it stands.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Shaded area at 3 pm in the hottest week
- Share of the benches in shade
- Roof area (cost)
- Hot afternoons a year (from weather data)

### Where numbers could come from
The sun's position can be calculated from the date and place, with no data. Hot days: Open-Meteo's free historical weather API, no key. Rhino and Ladybug if you'd rather draw it.

### Could use
render.py, to show parents the afternoon.

## 11. Rain tank

### The client
A community garden that wants to stop using tap water.

### In their words
> We collect rain off the shed roof but run out every July. How big a tank do we need, and is it worth it?

### What they decide
The tank size, and whether to add roof area.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Share of the summer's watering met by rain
- Days the tank runs dry
- Days it overflows
- Cost

### Where numbers could come from
Daily rainfall for the place over past years: Open-Meteo's free historical weather API, no key. The roof area and watering need, from the request.

### Could use
regs/ for a water authority's guidance on harvesting.

## 12. Warehouse reuse

### The client
An arts charity taking over a four-floor warehouse.

### In their words
> We need studios, a gallery, a print shop with heavy presses, and a café. Tell us what goes where, and what we'd have to strengthen.

### What they decide
Which uses go on which floor, and whether to strengthen a floor.

### What good might mean
Some numbers that could show it. Choose two or three, or your own. The limit's number is yours to set, with a reason.

- Share of the programme placed
- Floors needing strengthening
- Heavy uses above the ground floor
- Distance from the café to the street

### Where numbers could come from
The floors' sizes, loads and heights, from the request or a made-up survey file. Loads for each use from a guide you find.

### Could use
regs/ for a table of floor loads by use.
