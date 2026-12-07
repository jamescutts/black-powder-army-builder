// The home page's sample army (components/HomeView.tsx, under How it works), also drawn on the site's sharing card
// (lib/og.tsx). A few lines of a real French 1812 army from A Clash of Eagles, with its units' points from the list
// (the three line battalions make a regiment, which may take a Regimental Battery), and the issue the builder raises
// for it: a Heavy Cavalry Brigade with only one Infantry Brigade.

export const SAMPLE_ARMY = { name: "Davout's I Corps", list: "The French 1812", flag: "/flags/france.svg" };

export const SAMPLE_ROSTER = [
  { brigade: "Infantry Brigade", units: [{ name: "French Line Infantry", n: 3, points: 114 }, { name: "French Light Infantry", n: 1, points: 41 }, { name: "Regimental Battery", n: 1, points: 19 }] },
  { brigade: "Heavy Cavalry Brigade", units: [{ name: "Cuirassier", n: 2, points: 116 }] },
];

export const SAMPLE_ISSUE = "Heavy Cavalry Brigade: Requires at least 2 × Infantry Brigade (have 1)";

// Its army commander, as the list has him, with his portrait from the site's own (data/commander-portraits.json)
export const SAMPLE_COMMANDER = {
  name: "Marshal Davout",
  rating: "Staff Rating 9",
  points: 150,
  portrait: "/portraits/louis-nicolas-davout-250.jpg",
};

export const SAMPLE_TOTAL =
  SAMPLE_COMMANDER.points + SAMPLE_ROSTER.flatMap((b) => b.units).reduce((sum, u) => sum + u.points, 0);
