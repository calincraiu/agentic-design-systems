<!-- layout: diagram | where: app -->
<p class="kicker">Part 1 · A real site</p>

# Same tower, wrong sky

<div data-widget="figure" data-name="sun-angle" data-start="1" data-ghost></div>

<!-- notes -->
`park_sun`'s contract gives `London` as the default city, and its "Use it in a skill" row repeats it, because the measures were made for Session 2's site. Nothing broke when you ran it on DUMBO: the first number is simply about the wrong sky, and the receipt's `location` line is the only place that shows.

It matters. On 21 March the sun at noon stands about 38° above the horizon in London and 49° in New York (90° minus the latitude, 51.5° and 40.7°), so the same tower casts a shadow about 1.3 times its height in London and 0.9 times in New York. The tower from the task, 30 floors of 17 × 24 m with `corners = 0.5` on a 4-floor podium, takes 6.06 % of the park's sun with London's sun and 3.37 % with New York's. Against a limit of 5 %, the same tower would fail for the wrong reason.

A default is part of a contract: read it before you trust a number. If you wrote a `tower-check` in Session 2 with sun measures in it, its rows say `city = London` as well. Change them to `New York` yourself; the skill forbids Claude to change it.
