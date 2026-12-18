// THE LANTERN MARKET MASKS — campaign data. Every headline count is
// summed from this table by tools/verify.mjs, never asserted.
// 60 night markets x 8 festival nights = 480 levels, 3 medals each.
export const MARKETS = [
  "Ember Row","Saffron Steps","The Nine Bridges","Copper Arcade","Plum Court",
  "The Paper Wharf","Juniper Lane","Salt & Ribbon","The Clock Stalls","Violet Bazaar",
  "The Lantern Steps","Ginger Court","The Mask Sellers","Indigo Row","The Ferry Market",
  "Pomegranate Lane","The Brass Bazaar","Willow Arcade","The Night Bakery","Cedar Court",
  "The Ribbon Wharf","Amber Steps","The Puppet Stalls","Lotus Row","The Spice Bridges",
  "Marigold Court","The Velvet Arcade","Fig Lane","The Drum Market","Pearl Steps",
  "The Tea Wharf","Cinnamon Row","The Kite Stalls","Opal Court","The Honey Bazaar",
  "Bamboo Lane","The Mirror Arcade","Saffron Wharf","The Bell Stalls","Rose Court",
  "The Silk Bridges","Walnut Row","The Firefly Market","Jade Steps","The Cloth Wharf",
  "Pepper Lane","The Star Arcade","Almond Court","The River Stalls","Turmeric Row",
  "The Garland Market","Ivory Steps","The Noodle Wharf","Camphor Lane","The Drum Bridges",
  "Ochre Court","The Lantern Wharf","Mint Row","The Final Bazaar","Dawn Steps",
];
export const NIGHTS = ["First Lighting","Mask Night","Rain Festival","The Long Dusk",
  "Firecracker Eve","The Quiet Hour","Grand Illumination","Last Lantern"];
// 24 mask kinds: swapping to a fresh face is verb one.
export const MASKS = ["fox","crane","cat","owl","hare","tiger","frog","deer",
  "crow","bear","goat","snake","horse","mouse","pig","monkey","rooster","dog",
  "dragon","phoenix","turtle","crab","bee","moth"];
export const WARDENS = [
  { name:"MARA", role:"hunts the OLD mask", turn:1.4, wary:82 },
  { name:"TOBIN", role:"relights doused rows", turn:2.1, wary:44 },
  { name:"SEF", role:"listens for firecrackers", turn:0.8, wary:31 },
  { name:"INES", role:"checks faces at stalls", turn:1.4, wary:18 },
];
export function levelAt(index){
  const market = MARKETS[Math.floor(index/8)%60], night = NIGHTS[index%8];
  const seed = (index*2654435761)>>>0;
  return { index, market, night, seed,
    rows: 3+(seed%3), stalls: 8+(seed>>3)%7,
    purses: 12, bankPurses: 6,
    lanterns: 36+(seed>>5)%25,
    waryPeak: 62+(seed>>7)%21 }; // 62..82, bot-verified ceiling
}
export const LEVELS = Array.from({length:480},(_,i)=>levelAt(i));
export const COUNTS = { levels: LEVELS.length, medals: LEVELS.length*3,
  masks: MASKS.length, markets: MARKETS.length, nights: NIGHTS.length };
