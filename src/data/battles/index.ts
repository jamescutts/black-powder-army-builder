import type { HistoricalBattle, HistoricalCampaign, HistoricalEra, HistoricalForce } from "../types";
import { getNation, getSupplement, previewOf, upcomingSupplements } from "../index";
import { getRuleset, type Ruleset } from "../rulesets";
import campaignCommanders from "./campaign-commanders.json";
import albuera from "./albuera.json";
import pyramids from "./pyramids.json";
import nile from "./nile.json";
import hamptonRoads from "./hampton-roads.json";
import fortsJacksonStPhilip from "./forts-jackson-st-philip.json";
import mobileBay from "./mobile-bay.json";
import mountTabor from "./mount-tabor.json";
import abukir1799 from "./abukir-1799.json";
import canopus from "./canopus.json";
// The American War of Independence, from Epic Battles: Revolution!'s scenarios (scripts/forces/revolution.py)
import bunkerHill from "./bunker-hill.json";
import chattertonsHill from "./chattertons-hill.json";
import brandywine from "./brandywine.json";
import germantown from "./germantown.json";
import monmouth from "./monmouth.json";
import briarCreek from "./briar-creek.json";
import hangingRock from "./hanging-rock.json";
import cowpens from "./cowpens.json";
import guilfordCourthouse from "./guilford-courthouse.json";
import spencersOrdinary from "./spencers-ordinary.json";
// The rest of the war, on Rebellion!'s lists (scripts/forces/rebellion.py)
import princeton from "./princeton.json";
import hubbardton from "./hubbardton.json";
import bennington from "./bennington.json";
import bemisHeights from "./bemis-heights.json";
import newport from "./newport.json";
import camden from "./camden.json";
import weitzelsMill from "./weitzels-mill.json";
import eutawSprings from "./eutaw-springs.json";
import gloucesterPoint from "./gloucester-point.json";
import longIsland from "./long-island.json";
import trenton from "./trenton.json";
import freemansFarm from "./freemans-farm.json";
import kingsMountain from "./kings-mountain.json";
import yorktownRedoubts from "./yorktown-redoubts.json";
// The War of the Austrian Succession, on The Last Argument of Kings' lists (scripts/forces/austrian_succession.py)
import duna from "./duna.json";
import erastfer from "./erastfer.json";
import fraustadt from "./fraustadt.json";
import gadebusch from "./gadebusch.json";
import gemauerthof from "./gemauerthof.json";
import poniec from "./poniec.json";
import warsaw1705 from "./warsaw-1705.json";
import helsingborg from "./helsingborg.json";
import holowczyn from "./holowczyn.json";
import hummelshof from "./hummelshof.json";
import jakobstadt from "./jakobstadt.json";
import kalisz from "./kalisz.json";
import kliszow from "./kliszow.json";
import lesnaya from "./lesnaya.json";
import veprik from "./veprik.json";
import stAlbans1455 from "./st-albans-1455.json";
import bloreHeath from "./blore-heath.json";
import northampton from "./northampton.json";
import mortimersCross from "./mortimers-cross.json";
import stAlbans1461 from "./st-albans-1461.json";
import hedgeleyMoor from "./hedgeley-moor.json";
import hexham from "./hexham.json";
import edgcote from "./edgcote.json";
import edgehill from "./edgehill.json";
import marstonMoor from "./marston-moor.json";
import naseby from "./naseby.json";
import stratton from "./stratton.json";
import adwaltonMoor from "./adwalton-moor.json";
import lansdown from "./lansdown.json";
import roundwayDown from "./roundway-down.json";
import newbury1643 from "./newbury-1643.json";
import cheriton from "./cheriton.json";
import cropredyBridge from "./cropredy-bridge.json";
import tippermuir from "./tippermuir.json";
import aberdeen1644 from "./aberdeen-1644.json";
import inverlochy from "./inverlochy.json";
import auldearn from "./auldearn.json";
import alford from "./alford.json";
import kilsyth from "./kilsyth.json";
import philiphaugh from "./philiphaugh.json";
import powickBridge from "./powick-bridge.json";
import braddockDown from "./braddock-down.json";
import hoptonHeath from "./hopton-heath.json";
import chalgroveField from "./chalgrove-field.json";
import winceby from "./winceby.json";
import nantwich from "./nantwich.json";
import newbury1644 from "./newbury-1644.json";
import newburn from "./newburn.json";
import bristol1643 from "./bristol-1643.json";
import gloucester1643 from "./gloucester-1643.json";
import lostwithiel from "./lostwithiel.json";
import langport from "./langport.json";
import rowtonHeath from "./rowton-heath.json";
import stowOnTheWold from "./stow-on-the-wold.json";
import benburb from "./benburb.json";
import dungansHill from "./dungans-hill.json";
import rathmines from "./rathmines.json";
import drogheda from "./drogheda.json";
import stFagans from "./st-fagans.json";
import colchester1648 from "./colchester-1648.json";
import preston1648 from "./preston-1648.json";
import carbisdale from "./carbisdale.json";
import dunbar1650 from "./dunbar-1650.json";
import inverkeithing from "./inverkeithing.json";
import worcester1651 from "./worcester-1651.json";
import towton from "./towton.json";
import heraclea from "./heraclea.json";
import asculum from "./asculum.json";
import lilybaeum from "./lilybaeum.json";
import beneventum from "./beneventum.json";
import aous from "./aous.json";
import sparta from "./sparta.json";
import argos from "./argos.json";
import arar from "./arar.json";
import bibracte from "./bibracte.json";
import vosges from "./vosges.json";
import axona from "./axona.json";
import sabis from "./sabis.json";
import britain55 from "./britain-55.json";
import britain54 from "./britain-54.json";
import atuatuca from "./atuatuca.json";
import avaricum from "./avaricum.json";
import gergovia from "./gergovia.json";
import lutetia from "./lutetia.json";
import alesia from "./alesia.json";
import uxellodunum from "./uxellodunum.json";
import alleluia from "./alleluia.json";
import aylesford from "./aylesford.json";
import crayford from "./crayford.json";
import pevensey from "./pevensey.json";
import badon from "./badon.json";
import charford from "./charford.json";
import camlann from "./camlann.json";
import barnet from "./barnet.json";
import tewkesbury from "./tewkesbury.json";
import bosworth from "./bosworth.json";
import stokeField from "./stoke-field.json";
import malatitze from "./malatitze.json";
import napue from "./napue.json";
import palkane from "./palkane.json";
import narva from "./narva.json";
import poltava from "./poltava.json";
import pultusk1703 from "./pultusk-1703.json";
import saladen from "./saladen.json";
import stresow from "./stresow.json";
import mollwitz from "./mollwitz.json";
import dettingen from "./dettingen.json";
import fontenoy from "./fontenoy.json";
import soor from "./soor.json";
import rocoux from "./rocoux.json";
import lauffeld from "./lauffeld.json";
// The Seven Years' War in Europe, on The Last Argument of Kings' lists (scripts/forces/seven_years_war.py), with its
// fleet actions on Fleet Ledger
import minorca1756 from "./minorca-1756.json";
import lobositz from "./lobositz.json";
import prague from "./prague.json";
import kolin from "./kolin.json";
import hastenbeck from "./hastenbeck.json";
import grossJagersdorf from "./gross-jagersdorf.json";
import rossbach from "./rossbach.json";
import breslau from "./breslau.json";
import leuthen from "./leuthen.json";
// The War of the Spanish Succession, on The Last Argument of Kings' lists (scripts/forces/spanish_succession.py),
// with its two fleet actions on Fleet Ledger
import schellenberg from "./schellenberg.json";
import blenheim from "./blenheim.json";
import ramillies from "./ramillies.json";
import turin from "./turin.json";
import almansa from "./almansa.json";
import oudenarde from "./oudenarde.json";
import malplaquet from "./malplaquet.json";
import villaviciosa from "./villaviciosa.json";
import denain from "./denain.json";
import vigoBay from "./vigo-bay.json";
import malaga1704 from "./malaga-1704.json";
import chiari from "./chiari.json";
import luzzara from "./luzzara.json";
import friedlingen from "./friedlingen.json";
import hochstadt1703 from "./hochstadt-1703.json";
import cassano1705 from "./cassano-1705.json";
import calcinato from "./calcinato.json";
import wynendael from "./wynendael.json";
import saragossa1710 from "./saragossa-1710.json";
import brihuega from "./brihuega.json";
// The Jacobite Rising, on The Last Argument of Kings' lists (scripts/forces/jacobite.py)
import prestonpans from "./prestonpans.json";
import cliftonMoor from "./clifton-moor.json";
import inverurie from "./inverurie.json";
import falkirkMuir from "./falkirk-muir.json";
import culloden from "./culloden.json";
// The Anglo-Zulu War, from Zulu!'s scenarios and Wikipedia (scripts/forces/zulu.py)
import sihayosKraal from "./sihayos-kraal.json";
import zungwiniMountain from "./zungwini-mountain.json";
import nyezane from "./nyezane.json";
import isandlwana from "./isandlwana.json";
import rorkesDrift from "./rorkes-drift.json";
import hlobane from "./hlobane.json";
import khambula from "./khambula.json";
import gingindlovu from "./gingindlovu.json";
import eshowe from "./eshowe.json";
import intombe from "./intombe.json";
import zungeniMountain from "./zungeni-mountain.json";
import ulundi from "./ulundi.json";
// Egypt and the Sudan, from Blood on the Nile's scenarios (scripts/forces/nile.py)
import telElKebir from "./tel-el-kebir.json";
import shaikan from "./shaikan.json";
import firstElTeb from "./first-el-teb.json";
import secondElTeb from "./second-el-teb.json";
import abuKlea from "./abu-klea.json";
import khartoum from "./khartoum.json";
import omdurman from "./omdurman.json";
import bailen from "./bailen.json";
import berezina from "./berezina.json";
import borodino from "./borodino.json";
import bussaco from "./bussaco.json";
import corunna from "./corunna.json";
import appomattox from "./appomattox.json";
import sailorsCreek from "./sailors-creek.json";
import fiveForks from "./five-forks.json";
import monocacy from "./monocacy.json";
import newMarket from "./new-market.json";
import fortWagner from "./fort-wagner.json";
import brandyStation from "./brandy-station.json";
import vicksburg from "./vicksburg.json";
import championHill from "./champion-hill.json";
import chancellorsville from "./chancellorsville.json";
import stonesRiver from "./stones-river.json";
import fredericksburg from "./fredericksburg.json";
import perryville from "./perryville.json";
import corinth from "./corinth.json";
import antietam from "./antietam.json";
import secondManassas from "./second-manassas.json";
import cedarMountain from "./cedar-mountain.json";
import malvernHill from "./malvern-hill.json";
import gainesMill from "./gaines-mill.json";
import crossKeysPortRepublic from "./cross-keys-port-republic.json";
import sevenPines from "./seven-pines.json";
import firstWinchester from "./first-winchester.json";
import shiloh from "./shiloh.json";
import kernstown from "./kernstown.json";
import peaRidge from "./pea-ridge.json";
import fortDonelson from "./fort-donelson.json";
import millSprings from "./mill-springs.json";
import firstBullRun from "./first-bull-run.json";
import wilsonsCreek from "./wilsons-creek.json";
import dahlenkirchen from "./dahlenkirchen.json";
import eckau from "./eckau.json";
import fuentesDeOnoro from "./fuentes-de-onoro.json";
import gorodechno from "./gorodechno.json";
import klyastitsy from "./klyastitsy.json";
import krasnoi from "./krasnoi.json";
import kobrin from "./kobrin.json";
import bautzen from "./bautzen.json";
import brienne from "./brienne.json";
import grossbeeren from "./grossbeeren.json";
import wartenburg from "./wartenburg.json";
import hagelberg from "./hagelberg.json";
import dresden from "./dresden.json";
import kulm from "./kulm.json";
import luneburg from "./luneburg.json";
import kitzen from "./kitzen.json";
import lowenberg from "./lowenberg.json";
import goldberg from "./goldberg.json";
import gohrde from "./gohrde.json";
import altenburg from "./altenburg.json";
import leipzig from "./leipzig.json";
import liebertwolkwitz from "./liebertwolkwitz.json";
import laRothiere from "./la-rothiere.json";
import champaubert from "./champaubert.json";
import montmirail from "./montmirail.json";
import chateauThierry from "./chateau-thierry.json";
import vauchamps from "./vauchamps.json";
import mormant from "./mormant.json";
import montereau from "./montereau.json";
import barSurAube from "./bar-sur-aube.json";
import laubressel from "./laubressel.json";
import craonne from "./craonne.json";
import laon from "./laon.json";
import reims from "./reims.json";
import limonest from "./limonest.json";
import arcis from "./arcis-sur-aube.json";
import fereChampenoise from "./fere-champenoise.json";
import saintDizier from "./saint-dizier.json";
import paris from "./paris.json";
import haynau from "./haynau.json";
import rippach from "./rippach.json";
import luckau from "./luckau.json";
import mockernLeipzig from "./mockern-leipzig.json";
import reichenbach from "./reichenbach.json";
import katzbach from "./katzbach.json";
import plagwitz from "./plagwitz.json";
import dennewitz from "./dennewitz.json";
import hanau from "./hanau.json";
import ligny from "./ligny.json";
import lutzen from "./lutzen.json";
import mockern from "./mockern.json";
import medinaDeRioseco from "./medina-de-rioseco.json";
import maloyaroslavets from "./maloyaroslavets.json";
import mesoten from "./mesoten.json";
import mir from "./mir.json";
import polotsk from "./polotsk.json";
import polotsk2 from "./polotsk-2.json";
import quatreBras from "./quatre-bras.json";
import orthez from "./orthez.json";
import ostrovno from "./ostrovno.json";
import rolica from "./rolica.json";
import romanov from "./romanov.json";
import salamanca from "./salamanca.json";
import smolensk from "./smolensk.json";
import sorauren from "./sorauren.json";
import saltanovka from "./saltanovka.json";
import talavera from "./talavera.json";
import tarutino from "./tarutino.json";
import valutino from "./valutino.json";
import vimeiro from "./vimeiro.json";
import vitoria from "./vitoria.json";
import vyazma from "./vyazma.json";
import waterloo from "./waterloo.json";
import wavre from "./wavre.json";
import {
  nivelle,
  ocana,
  somosierra,
  toulouse,
  almeida,
  badajoz,
  burgos,
  ciudadRodrigo,
  gerona,
  pamplona,
  sanSebastian,
  saragossa,
  saragossa2,
  tarragona,
  danzig,
  torgau,
  hamburg,
  sehested,
  soissons,
  wertingen,
  haslach,
  elchingen,
  ulm,
  amstetten,
  durenstein,
  schongrabern,
  austerlitz,
  schleiz,
  saalfeld,
  jena,
  auerstedt,
  halle,
  prenzlau,
  lubeck,
  czarnowo,
  pultusk,
  golymin,
  mohrungen,
  eylau,
  ostroleka,
  danzig1807,
  guttstadt,
  heilsberg,
  friedland,
  teugenHausen,
  abensberg,
  landshut,
  eckmuhl,
  regensburg,
  neumarkt,
  ebelsberg,
  aspernEssling,
  raab,
  wagram,
  znaim,
  gettysburg,
  chickamauga,
  chattanooga,
  wilderness,
  spotsylvania,
  resaca,
  coldHarbor,
  kennesawMountain,
  peachtreeCreek,
  atlanta,
  crater,
  cedarCreek,
  franklin,
  nashville,
  bentonville,
  alma,
  balaclava,
  inkerman,
  eupatoria,
  chernaya,
  malakoff,
  ruthven1745,
  carlisle1745,
  carlisle1745b,
  stirling1746,
  inverness1746,
  fortAugustus1746,
  blairCastle,
  fortWilliam,
  chotusitz,
  hohenfriedberg,
  kesselsdorf,
  noteborg,
  thorn1703,
  narva1704,
  perevolochna,
  riga1710,
  viborg1710,
  bender,
  tonning1713,
  stralsund1715,
  fredriksten,
  wakefield,
  losecoatField,
} from "./planned";

const FRANCE = { name: "France", src: "/flags/france.svg" };

/**
 * Campaigns, in the order they were fought, each with its battles in order, whose historical forces can be opened
 * as new lists. To add a battle, write src/data/battles/<battle-id>.json (a HistoricalBattle naming its
 * campaign's id) and import it here. Run `npm run check:forces` to see that every force builds and what
 * it breaks of its list's rules.
 */
const allCampaigns: HistoricalCampaign[] = [
  // From Hail Caesar's supplements: each campaign is the war one of them covers, its battles still to come
  {
    id: "pyrrhic-wars",
    supplements: ["the-pyrrhic-wars"],
    name: "The Pyrrhic Wars",
    dates: "280–272 BC",
    art: {
      src: "/art/bertholet-flemal-death-of-pyrrhus-960.jpg",
      title: "The Death of Pyrrhus",
      artist: "Bertholet Flémal",
      date: "before 1675",
      page: "https://commons.wikimedia.org/wiki/File:Bertholet_Fl%C3%A9mal_-_La_Mort_de_Pyrrhus_(avant_1675).jpg",
      focus: "center 45%",
    },
    sides: [
      { name: "Pyrrhus and the Greeks of Italy", flags: [{ name: "Epirus", src: "/flags/epirus-thunderbolt.svg" }, { name: "Tarentum", src: "/flags/taras-trident.svg" }, { name: "The Samnites", src: "/flags/samnite-discs.svg" }] },
      { name: "Rome, Carthage and Macedon", flags: [{ name: "Rome", src: "/flags/spqr.svg" }, { name: "Carthage", src: "/flags/tanit.svg" }, { name: "Macedon", src: "/flags/antigonid-shield.svg" }] },
    ],
    summary:
      "Tarentum called Pyrrhus of Epirus over the sea to fight Rome, and his phalanx and elephants won at Heraclea and Asculum at such a cost that a victory like his still bears his name. He crossed to Sicily to drive out the Carthaginians, came back to be held at Beneventum, and turned on Macedon and Sparta, to be killed in the streets of Argos.",
  },
  {
    id: "gallic-wars",
    supplements: ["caesars-gallic-wars"],
    name: "Caesar's Gallic Wars",
    dates: "58–50 BC",
    art: {
      src: "/art/melchior-feselen-siege-of-alesia-960.jpg",
      title: "The Siege of Alesia",
      artist: "Melchior Feselen",
      date: "1533",
      page: "https://commons.wikimedia.org/wiki/File:Melchior_Feselen_-_Belagerung_der_Stadt_Alesia_(1533).jpg",
      // The battle before the walls, under the camp and the town
      focus: "center 62%",
    },
    sides: [
      { name: "Rome", flags: [{ name: "Caesar's legions", src: "/flags/spqr.svg" }] },
      { name: "The Gauls, Belgae, Germans and Britons", flags: [{ name: "Gauls", src: "/flags/boar-standard.svg" }, { name: "Helvetii", src: "/flags/torc.svg" }, { name: "Belgae", src: "/flags/belgic-horse.svg" }, { name: "Germani", src: "/flags/stag.svg" }, { name: "Britons", src: "/flags/uffington-horse.svg" }] },
    ],
    summary:
      "Caesar turned back the migrating Helvetii and Ariovistus's Germans, broke the Belgae on the Sabis and twice crossed to Britain, conquering Gaul tribe by tribe. When Vercingetorix raised the whole country against him he was beaten off at Gergovia, but shut the Gallic army up in Alesia and held his double ring of walls against the host that came to relieve it.",
  },
  {
    id: "arthurian-britain",
    supplements: ["once-and-future-king"],
    name: "Arthurian Britain",
    dates: "c. 410–537",
    art: {
      src: "/art/burne-jones-last-sleep-of-arthur-960.jpg",
      title: "The Last Sleep of Arthur in Avalon",
      artist: "Edward Burne-Jones",
      date: "1881–1898",
      page: "https://commons.wikimedia.org/wiki/File:Burne-Jones_Last_Sleep_of_Arthur_in_Avalon_v2.jpg",
    },
    sides: [
      { name: "The Britons", flags: [{ name: "Arthurian British", src: "/flags/pendragon.svg" }, { name: "Britons of the Age of Tyrants", src: "/flags/arthur-crowns.svg" }, { name: "Welsh", src: "/flags/wales.svg" }] },
      { name: "Saxons, Picts and Scots", flags: [{ name: "Saxons", src: "/flags/saxon-white-dragon.svg" }, { name: "Picts", src: "/flags/pictish-symbol.svg" }, { name: "Scots and Irish", src: "/flags/green-harp.svg" }] },
    ],
    summary:
      "With the legions gone, the Britons' kings hired Saxons to hold off the Picts and the Scots, only for the Saxons to turn on them and take the east. The chronicles tell of Ambrosius rallying the Britons and Arthur leading them through twelve battles to the victory of Mount Badon, which held the Saxons back for a generation, until he fell with Mordred at Camlann.",
  },
  {
    id: "wars-of-the-roses",
    supplements: ["the-wars-of-the-roses"],
    name: "The Wars of the Roses",
    dates: "1455–1487",
    art: {
      src: "/art/battle-of-bosworth-cooper-960.jpg",
      title: "The Battle of Bosworth",
      artist: "Abraham Cooper",
      page: "https://commons.wikimedia.org/wiki/File:Abraham_Cooper_-_Battle_of_Bosworth_-_1959.9_-_Dallas_Museum_of_Art.jpg",
      focus: "center 60%",
    },
    sides: [
      { name: "The House of York", flags: [{ name: "York", src: "/flags/rose-york.svg" }] },
      { name: "Lancaster and Tudor", flags: [{ name: "Lancaster", src: "/flags/rose-lancaster.svg" }, { name: "Tudor", src: "/flags/rose-tudor.svg" }] },
    ],
    summary:
      "Under the feeble Henry VI, Richard of York and his Neville allies took up arms against the king's favourites, and the crown passed back and forth in thirty years of battles between the houses of York and Lancaster. Edward IV won it at Towton and kept it at Barnet and Tewkesbury; his brother Richard III lost it to Henry Tudor at Bosworth, and Stoke ended the last Yorkist rising.",
  },
  // From Pike & Shotte's To Kill a King: its battles listed in planned.ts, with forces to come
  {
    id: "british-civil-wars",
    supplements: ["to-kill-a-king"],
    name: "The British Civil Wars",
    dates: "1639–1651",
    subtitle: "The English Civil War, and the wars in Scotland and Ireland",
    art: {
      src: "/art/ward-battle-of-marston-moor-960.jpg",
      title: "The Battle of Marston Moor, 1644",
      artist: "James Ward",
      date: "1829",
      page: "https://commons.wikimedia.org/wiki/File:James_Ward_(1769-1859)_-_The_Battle_of_Marston_Moor,_1644_-_HUTCM-88_-_Cromwell_Museum.jpg",
    },
    sides: [
      { name: "The King and his allies", flags: [{ name: "The Royalists", src: "/flags/royal-standard-england-1603.svg" }, { name: "Montrose's Scots Royalists", src: "/flags/royal-banner-scotland.svg" }, { name: "Confederate Ireland", src: "/flags/confederate-ireland.svg" }] },
      { name: "Parliament and the Covenanters", flags: [{ name: "Parliament", src: "/flags/parliament.svg" }, { name: "The Covenanters", src: "/flags/covenanter.svg" }] },
    ],
    summary:
      "Charles I's quarrels with his subjects in all three of his kingdoms became war: the Scots Covenanters beat him in the Bishops' Wars, Ireland rose in 1641, and in 1642 King and Parliament fought for England. Rupert's cavalry won the first years, but Marston Moor lost the king the north and the New Model Army broke him at Naseby, while Montrose won six battles for him in Scotland. Charles was beheaded in 1649; Cromwell crushed Ireland and the Scots, and his son's last throw ended at Worcester.",
  },
  // From Black Powder's The Last Argument of Kings (and, for the French and Indian War, A Dark and Bloody Ground):
  // the Jacobite Rising's battles are written (scripts/forces/jacobite.py), its sieges listed in planned.ts, and the War of the Austrian Succession's written (scripts/forces/austrian_succession.py) where there are orders of battle, the rest listed in planned.ts; the Great Northern War's battles written (scripts/forces/great_northern_war.py) with their armies still to come, its sieges listed in planned.ts; the War of the Spanish Succession's battles written (scripts/forces/spanish_succession.py), with its two fleet actions on Fleet Ledger; the Seven Years' War's battles of 1756–1757 written (scripts/forces/seven_years_war.py), with Minorca on Fleet Ledger; the rest are placeholders still to come
  {
    id: "spanish-succession",
    supplements: ["last-argument-of-kings"],
    name: "The War of the Spanish Succession",
    dates: "1701–1714",
    art: {
      src: "/art/john-churchill-1st-duke-of-marlborough-1650-1722-and-prince-eugene-of-savoy-1663-1736-on-horseback-at-the-battle-of-blenheim-hochstedt-960.jpg",
      title: "Marlborough and Prince Eugene at the Battle of Blenheim",
      artist: "Jan van Huchtenburgh",
      date: "c. 1704–1733",
      page: "https://commons.wikimedia.org/wiki/File:John_Churchill,_1st_Duke_of_Marlborough_(1650%E2%80%931722)_and_Prince_Eugene_of_Savoy_(1663%E2%80%931736),_on_horseback_at_the_Battle_of_Blenheim_(Hochstedt).jpg",
      // Keep the two commanders in view
      focus: "45% 55%",
    },
    sides: [
      { name: "The Grand Alliance", flags: [{ name: "Great Britain", src: "/flags/britain-1707.svg" }, { name: "Austria", src: "/flags/austria.svg" }, { name: "Dutch Republic", src: "/flags/netherlands.svg" }] },
      { name: "France and its allies", flags: [{ name: "France", src: "/flags/france-bourbon.svg" }, { name: "Spain", src: "/flags/spain-burgundy.svg" }, { name: "Bavaria", src: "/flags/bavaria.svg" }] },
    ],
    summary:
      "When the last Habsburg king of Spain left his crown to a grandson of Louis XIV, Britain, Austria and the Dutch went to war to keep France and Spain apart. Marlborough and Prince Eugene beat the French at Blenheim, Ramillies, Oudenarde and Malplaquet, while the war in Spain swung back and forth until the peace of Utrecht.",
  },
  {
    id: "great-northern-war",
    supplements: ["last-argument-of-kings"],
    name: "The Great Northern War",
    dates: "1700–1721",
    art: {
      src: "/art/marten-s-poltava-960.jpg",
      title: "The Battle of Poltava",
      artist: "Pierre-Denis Martin",
      date: "1726",
      page: "https://commons.wikimedia.org/wiki/File:Marten%27s_Poltava.jpg",
    },
    sides: [
      { name: "Sweden", flags: [{ name: "Sweden", src: "/flags/sweden.svg" }] },
      { name: "Russia and its allies", flags: [{ name: "Russia", src: "/flags/russia.svg" }, { name: "Saxony", src: "/flags/saxony.svg" }] },
    ],
    summary:
      "Russia, Saxony-Poland and Denmark fell on Sweden and its young king, Charles XII, who beat them one by one, from the snowstorm at Narva to Poland, before marching on Moscow. Peter the Great's new army destroyed his at Poltava, and Russia took Sweden's place as the great power of the north.",
  },
  {
    id: "austrian-succession",
    supplements: ["last-argument-of-kings"],
    name: "The War of the Austrian Succession",
    dates: "1740–1748",
    art: {
      src: "/art/the-battle-of-fontenoy-11th-may-1745-960.png",
      title: "The Battle of Fontenoy",
      artist: "Horace Vernet",
      date: "1828",
      page: "https://commons.wikimedia.org/wiki/File:The_Battle_of_Fontenoy,_11th_May_1745.png",
    },
    sides: [
      { name: "Austria and its allies", flags: [{ name: "Austria", src: "/flags/austria.svg" }, { name: "Great Britain", src: "/flags/britain-1707.svg" }, { name: "Dutch Republic", src: "/flags/netherlands.svg" }] },
      { name: "Prussia, France and Bavaria", flags: [{ name: "Prussia", src: "/flags/prussia.png" }, { name: "France", src: "/flags/france-bourbon.svg" }, { name: "Bavaria", src: "/flags/bavaria.svg" }] },
    ],
    summary:
      "Frederick the Great seized Silesia from the young Maria Theresa, and France and Bavaria joined in to carve up her inheritance. Frederick's army won at Mollwitz, Hohenfriedberg and Kesselsdorf; in Flanders, Saxe's French beat the British, Hanoverians and Dutch at Fontenoy and took the Austrian Netherlands.",
  },
  {
    id: "jacobite-rising",
    supplements: ["last-argument-of-kings"],
    name: "The Jacobite Rising",
    dates: "1745–1746",
    art: {
      src: "/art/attributed-to-david-morier-1705-70-an-incident-in-the-rebellion-of-1745-rcin-401243-royal-collection-960.jpg",
      title: "An Incident in the Rebellion of 1745",
      artist: "attributed to David Morier",
      date: "c. 1745–1785",
      page: "https://commons.wikimedia.org/wiki/File:Attributed_to_David_Morier_(1705%5E-70)_-_An_Incident_in_the_Rebellion_of_1745_-_RCIN_401243_-_Royal_Collection.jpg",
    },
    sides: [
      { name: "Great Britain", flags: [{ name: "Great Britain", src: "/flags/britain-1707.svg" }] },
      { name: "The Jacobites", flags: [{ name: "Jacobites", src: "/flags/jacobite-standard.svg" }] },
    ],
    summary:
      "Charles Edward Stuart landed in the Highlands to win back his grandfather's throne. His clans routed Cope at Prestonpans and marched as far as Derby before turning back; they beat Hawley at Falkirk, but were destroyed by Cumberland's army on Culloden Moor.",
  },
  {
    id: "seven-years-war",
    supplements: ["last-argument-of-kings"],
    name: "The Seven Years' War in Europe",
    dates: "1756–1763",
    art: {
      src: "/art/prussian-infantry-advance-at-leuthen-960.jpg",
      title: "Prussian infantry advance at Leuthen",
      artist: "Carl Röchling",
      date: "c. 1890",
      page: "https://commons.wikimedia.org/wiki/File:Prussian_infantry_advance_at_Leuthen.jpg",
    },
    sides: [
      { name: "Prussia and Britain", flags: [{ name: "Prussia", src: "/flags/prussia.png" }, { name: "Great Britain", src: "/flags/britain-1707.svg" }] },
      { name: "Austria, France, Russia and Sweden", flags: [{ name: "Austria", src: "/flags/austria.svg" }, { name: "France", src: "/flags/france-bourbon.svg" }, { name: "Russia", src: "/flags/russia.svg" }, { name: "Sweden", src: "/flags/sweden.svg" }] },
    ],
    summary:
      "Austria, France and Russia combined to cut Prussia down. Frederick fought them on every side, beating the French at Rossbach and the Austrians at Leuthen within a month and bleeding at Zorndorf and Kunersdorf, while Ferdinand of Brunswick's British and Hanoverians held the French off at Minden, until Russia changed sides and Prussia survived.",
  },
  {
    id: "french-indian-war",
    supplements: ["dark-and-bloody-ground", "last-argument-of-kings"],
    name: "The French and Indian War",
    dates: "1754–1763",
    art: {
      src: "/art/benjamin-west-005-960.jpg",
      title: "The Death of General Wolfe",
      artist: "Benjamin West",
      date: "1770",
      page: "https://commons.wikimedia.org/wiki/File:Benjamin_West_005.jpg",
    },
    sides: [
      { name: "Britain and its colonies", flags: [{ name: "Great Britain", src: "/flags/britain-1707.svg" }] },
      { name: "New France", flags: [{ name: "France", src: "/flags/france-bourbon.svg" }] },
    ],
    summary:
      "Britain and France fought for North America through the forests of the Ohio and the lakes, with colonial rangers and Indian allies on both sides. Braddock's column was destroyed on the Monongahela and Abercromby's army at Ticonderoga, before Louisbourg fell and Wolfe beat Montcalm on the Plains of Abraham above Quebec.",
  },
  {
    id: "wars-in-india",
    supplements: ["last-argument-of-kings"],
    name: "The Wars in India",
    dates: "1746–1763",
    art: {
      src: "/art/robert-clive-and-mir-jafar-after-the-battle-of-plassey-1757-by-francis-hayman-960.jpg",
      title: "Robert Clive and Mir Jafar after the Battle of Plassey",
      artist: "Francis Hayman",
      date: "c. 1760",
      page: "https://commons.wikimedia.org/wiki/File:Robert_Clive_and_Mir_Jafar_after_the_Battle_of_Plassey,_1757_by_Francis_Hayman.jpg",
    },
    sides: [
      { name: "The British East India Company", flags: [{ name: "Great Britain", src: "/flags/britain-1707.svg" }] },
      { name: "The French and the Nawab of Bengal", flags: [{ name: "France", src: "/flags/france-bourbon.svg" }, { name: "Nawab of Bengal" }] },
    ],
    summary:
      "The British and French East India companies fought for the Carnatic through rival princes, with sepoys trained in the European way. Clive held Arcot and beat the Nawab of Bengal at Plassey, and Eyre Coote's victory at Wandiwash ended French hopes in India.",
  },
  // Revolution!'s scenarios' forces are on its own lists, the rest of the war's on Rebellion!'s
  {
    id: "american-revolution",
    supplements: ["rebellion", "epic-battles-revolution"],
    name: "The American War of Independence",
    dates: "1775–1783",
    art: {
      src: "/art/surrender-of-lord-cornwallis-960.jpg",
      title: "Surrender of Lord Cornwallis",
      artist: "John Trumbull",
      date: "1820",
      page: "https://commons.wikimedia.org/wiki/File:Surrender_of_Lord_Cornwallis.jpg",
    },
    sides: [
      { name: "Great Britain", flags: [{ name: "Great Britain", src: "/flags/britain-1707.svg" }] },
      { name: "The United States and their allies", flags: [{ name: "United States", src: "/flags/usa-1777.svg" }, { name: "France", src: "/flags/france-bourbon.svg" }, { name: "Spain", src: "/flags/spain-burgundy.svg" }] },
    ],
    summary:
      "Britain's American colonies rose against the Crown, and for eight years redcoats, Hessians and Loyalists fought Washington's Continentals and the militia, from Bunker Hill and Saratoga to the war in the South at Camden, Cowpens and Guilford Courthouse, until the French helped trap Cornwallis at Yorktown.",
  },
  // Army lists: Blood in the Sands, Tim Richardson's community supplement, whose scenarios give its battles' forces
  {
    id: "egypt-1798",
    supplements: ["blood-in-the-sands"],
    name: "The Campaign in Egypt and Syria",
    dates: "1798–1801",
    art: {
      src: "/art/jean-leon-gerome-bonaparte-before-the-sphinx-960.jpg",
      title: "Bonaparte Before the Sphinx",
      artist: "Jean-Léon Gérôme",
      date: "1868",
      page: "https://commons.wikimedia.org/wiki/File:Jean-L%C3%A9on_G%C3%A9r%C3%B4me_-_Bonaparte_Before_the_Sphinx.jpg",
    },
    sides: [
      { name: "France", flags: [FRANCE] },
      { name: "The Mamelukes, the Ottoman Empire and Britain", flags: [{ name: "Ottoman Empire", src: "/flags/ottoman-empire.svg" }, { name: "Britain", src: "/flags/britain.svg" }] },
    ],
    summary:
      "Bonaparte sailed for Egypt to strike at Britain's road to India. He beat the Mamelukes at the Pyramids and took Cairo, but Nelson burned his fleet in Aboukir Bay and left the army stranded. He marched into Syria and failed before Acre, threw a Turkish landing into the sea at Abukir and sailed for France; Kléber and then Menou held Egypt until Abercromby's British and the Ottomans forced its surrender in 1801.",
  },
  // Army lists: A Clash of Eagles' 1812 lists stand in for every army of 1805 (France, Bavaria, Württemberg,
  // Austria and Russia); there is no list of the 1805 Austrians or Russians of its own.
  {
    id: "ulm-austerlitz-1805",
    name: "The Ulm and Austerlitz Campaign",
    dates: "September–December 1805",
    sides: [
      { name: "France and her allies", flags: [FRANCE, { name: "Bavaria", src: "/flags/bavaria.svg" }, { name: "Württemberg", src: "/flags/wurttemberg.svg" }, { name: "Baden", src: "/flags/baden.svg" }] },
      { name: "The Third Coalition", flags: [{ name: "Austria", src: "/flags/austria.svg" }, { name: "Russia", src: "/flags/russia.svg" }] },
    ],
    summary:
      "The Grande Armée marched from the Channel coast to the Rhine and wheeled round behind Mack's Austrians in Bavaria before the Russians could join them, shutting him into Ulm after Wertingen, Haslach and Elchingen, where he surrendered his army. Napoleon followed Kutuzov's Russians down the Danube past Amstetten, Dürenstein and Schöngrabern, took Vienna, and in December beat the Tsar's and the Emperor Francis's armies together at Austerlitz.",
  },
  // Army lists: the community Prussia (1806) list covers the Prussians; A Clash of Eagles' 1812 lists stand in
  // for the French and the Saxons.
  {
    id: "jena-1806",
    name: "The Jena Campaign",
    dates: "October–November 1806",
    art: {
      src: "/art/charles-meynier-entree-de-napoleon-a-berlin-27-octobre-1806-960.jpg",
      title: "Napoleon's Entry into Berlin, 27 October 1806",
      artist: "Charles Meynier",
      date: "1810",
      page: "https://commons.wikimedia.org/wiki/File:Charles_Meynier_-_Entr%C3%A9e_de_Napol%C3%A9on_%C3%A0_Berlin._27_octobre_1806.jpg",
    },
    sides: [
      { name: "France", flags: [FRANCE] },
      { name: "The Fourth Coalition", flags: [{ name: "Prussia", src: "/flags/prussia.png" }, { name: "Saxony", src: "/flags/saxony.svg" }] },
    ],
    summary:
      "Prussia went to war alone against Napoleon, and the Grande Armée came north through the Thuringian Forest in three columns, brushing aside the Prussians at Schleiz and Saalfeld. On one day in October Napoleon beat Hohenlohe at Jena while Davout's single corps beat the main Prussian army at Auerstedt, and in the pursuit that followed, through Halle, Prenzlau and Lübeck, the old army of Frederick the Great was hunted down and its fortresses gave up one after another.",
  },
  // Army lists: the community Prussia (1806) list covers the Prussians; A Clash of Eagles' 1812 lists stand in
  // for the French, the Russians, the Poles and the Saxons.
  {
    id: "poland-1807",
    name: "The Polish Campaign",
    dates: "December 1806 – June 1807",
    sides: [
      { name: "France and her allies", flags: [FRANCE, { name: "Poland", src: "/flags/poland.svg" }, { name: "Saxony", src: "/flags/saxony.svg" }] },
      { name: "The Fourth Coalition", flags: [{ name: "Russia", src: "/flags/russia.svg" }, { name: "Prussia", src: "/flags/prussia.png" }] },
    ],
    summary:
      "With Prussia beaten, Napoleon marched into Poland to meet the Russians coming to its aid, and the war went on through the winter in mud and snow, from Czarnowo, Pułtusk and Golymin to the frozen slaughter of Eylau, where neither army could claim to have won. In the spring Lefebvre took Danzig, and in June, after Guttstadt and Heilsberg, Napoleon caught Bennigsen's army with its back to the Alle at Friedland and broke it, and the Tsar made peace at Tilsit.",
  },
  // Army lists: A Clash of Eagles' 1812 lists stand in for every army of 1809: the French, the Confederation of
  // the Rhine, Bavaria, Saxony, Württemberg, the Kingdom of Italy and Austria.
  {
    id: "danube-1809",
    name: "The Danube Campaign",
    dates: "April–July 1809",
    sides: [
      { name: "France and her allies", flags: [FRANCE, { name: "Bavaria", src: "/flags/bavaria.svg" }, { name: "Saxony", src: "/flags/saxony.svg" }, { name: "Württemberg", src: "/flags/wurttemberg.svg" }, { name: "Kingdom of Italy", src: "/flags/italy-napoleonic.png" }] },
      { name: "The Fifth Coalition", flags: [{ name: "Austria", src: "/flags/austria.svg" }] },
    ],
    summary:
      "With Napoleon's best troops in Spain, Austria struck first, Archduke Charles crossing into Bavaria in April. Napoleon came up and in five days of fighting, at Teugen-Hausen, Abensberg, Landshut, Eckmühl and Regensburg, threw him back over the Danube, and marched down the river to Vienna. His first crossing of the Danube was beaten at Aspern-Essling, but in July, joined by Eugène's army from Italy, victor at Raab, he crossed again and won at Wagram, and after Znaim Austria sought an armistice.",
  },
  // Still to come: shown as a card of its own, with no page until it has battles
  {
    id: "peninsular-war",
    supplements: ["albion-triumphant-1"],
    name: "The Peninsular War",
    dates: "1808–1814",
    art: {
      src: "/art/louis-francois-lejeune-battle-of-somosierra-november-30-1808-960.jpg",
      title: "The Battle of Somosierra",
      artist: "Louis-François Lejeune",
      date: "1810",
      page: "https://commons.wikimedia.org/wiki/File:Louis-Fran%C3%A7ois_Lejeune_-_Battle_of_Somosierra,_November_30,_1808.jpg",
    },
    sides: [
      { name: "France", flags: [{ name: "France", src: "/flags/france.svg" }] },
      { name: "The allies", flags: [{ name: "Britain", src: "/flags/britain.svg" }, { name: "Spain", src: "/flags/spain.svg" }] },
    ],
    summary:
      "Six years of war in Spain and Portugal, as Wellington's British and Portuguese army, the Spanish and the guerrillas fought the French armies across the Peninsula, from Vimeiro and Talavera to Salamanca and Vitoria.",
  },
  {
    id: "russia-1812",
    supplements: ["clash-of-eagles"],
    name: "The Russian Campaign",
    dates: "June–December 1812",
    art: {
      src: "/art/de-overtocht-over-de-berezina-960.jpg",
      title: "The Crossing of the Berezina",
      artist: "Jan Hoynck van Papendrecht",
      date: "1908–09",
      page: "https://commons.wikimedia.org/wiki/File:De_overtocht_over_de_Berezina.jpg",
    },
    sides: [
      { name: "The Grande Armée", flags: [{ name: "France", src: "/flags/france.svg" }, { name: "Grand Duchy of Warsaw", src: "/flags/grand-duchy-warsaw.svg" }, { name: "Austria", src: "/flags/austria.svg" }, { name: "Prussia", src: "/flags/prussia.png" }, { name: "Saxony", src: "/flags/saxony.svg" }] },
      { name: "Russia", flags: [{ name: "Russia", src: "/flags/russia.svg" }] },
    ],
    summary:
      "Napoleon crossed the Niemen in June with the largest army Europe had seen, drawn from France and half the continent. The Russian armies fell back before it, fighting rearguard actions from Mir and Ostrovno to Smolensk, until Kutuzov stood at Borodino. Napoleon took Moscow but not the peace he sought, and the retreat through the winter, harried at Maloyaroslavets, Vyazma and Krasnoi and across the Berezina, destroyed his army, while on the flanks Austrians, Saxons and Prussians fought campaigns of their own.",
  },
  {
    id: "liberation-1813",
    name: "The War of Liberation",
    dates: "1813",
    art: {
      src: "/art/declaration-of-victory-after-the-battle-of-leipzig-1813-by-johann-peter-krafft-960.jpg",
      title: "The Declaration of Victory after the Battle of Leipzig",
      artist: "Johann Peter Krafft",
      date: "1839",
      page: "https://commons.wikimedia.org/wiki/File:Declaration_of_victory_after_the_Battle_of_Leipzig,_1813_(by_Johann_Peter_Krafft).jpg",
    },
    sides: [
      { name: "France and her allies", flags: [{ name: "France", src: "/flags/france.svg" }, { name: "Saxony", src: "/flags/saxony.svg" }, { name: "Grand Duchy of Warsaw", src: "/flags/grand-duchy-warsaw.svg" }, { name: "Kingdom of Italy", src: "/flags/italy-napoleonic.png" }, { name: "Westphalia", src: "/flags/westphalia.svg" }] },
      { name: "The Sixth Coalition", flags: [{ name: "Russia", src: "/flags/russia.svg" }, { name: "Prussia", src: "/flags/prussia.png" }, { name: "Austria", src: "/flags/austria.svg" }, { name: "Sweden", src: "/flags/sweden.svg" }, { name: "Britain", src: "/flags/britain.svg" }] },
    ],
    summary:
      "With the Grande Armée lost in Russia, Prussia rose and joined the Tsar. Napoleon came back into Saxony with a new army of conscripts and beat the allies at Lützen and Bautzen, then agreed an armistice that brought Austria and Sweden in against him. In the autumn his marshals were beaten in turn at Großbeeren, the Katzbach, Kulm and Dennewitz while he won at Dresden, until the allied armies closed on him at Leipzig; Bavaria changed sides, and he fought his way home through Hanau to the Rhine, leaving garrisons besieged behind him from Danzig to Hamburg.",
  },
  {
    id: "france-1814",
    name: "The Campaign in France",
    dates: "January–March 1814",
    art: {
      src: "/art/jean-louis-ernest-meissonier-campagne-de-france-960.jpg",
      title: "1814, Campagne de France",
      artist: "Ernest Meissonier",
      date: "1864",
      page: "https://commons.wikimedia.org/wiki/File:Jean-Louis-Ernest_Meissonier-Campagne_de_France.jpg",
    },
    sides: [
      { name: "France", flags: [{ name: "France", src: "/flags/france.svg" }] },
      { name: "The Sixth Coalition", flags: [{ name: "Russia", src: "/flags/russia.svg" }, { name: "Prussia", src: "/flags/prussia.png" }, { name: "Austria", src: "/flags/austria.svg" }, { name: "Bavaria", src: "/flags/bavaria.svg" }, { name: "Württemberg", src: "/flags/wurttemberg.svg" }] },
    ],
    summary:
      "The allies crossed the Rhine in the winter and marched on Paris in two armies, Blücher's along the Marne and Schwarzenberg's along the Seine. Beaten at La Rothière, Napoleon turned on them with a small army of veterans, conscripts and National Guards, and in the Six Days of February broke Blücher's corps one by one at Champaubert, Montmirail, Château-Thierry and Vauchamps, then threw Schwarzenberg back at Montereau. But Craonne, Laon and Arcis-sur-Aube wore him down, and when the allies marched past him on Paris the city fell, and he abdicated at Fontainebleau.",
  },
  {
    id: "hundred-days",
    supplements: ["albion-triumphant-2"],
    name: "The Hundred Days",
    dates: "June 1815",
    art: {
      src: "/art/1815-06-18-adolph-northen-oil-on-canvas-die-verteidigung-des-meierhofes-la-haye-sainte-bei-waterloo-historisches-museum-hannover-960.webp",
      title: "The Defence of La Haye Sainte",
      artist: "Adolph Northen",
      page: "https://commons.wikimedia.org/wiki/File:1815-06-18_Adolph_Northen_oil_on_canvas_Die_Verteidigung_des_Meierhofes_La_Haye_Sainte_bei_Waterloo,_Historisches_Museum_Hannover.webp",
    },
    sides: [
      { name: "France", flags: [{ name: "France", src: "/flags/france.svg" }] },
      { name: "The Seventh Coalition", flags: [{ name: "Britain", src: "/flags/britain.svg" }, { name: "United Netherlands", src: "/flags/netherlands.svg" }, { name: "Brunswick", src: "/flags/brunswick.svg" }, { name: "Nassau", src: "/flags/nassau.svg" }, { name: "Prussia", src: "/flags/prussia.png" }] },
    ],
    summary:
      "Napoleon's return from Elba ended in four days in Belgium. He struck between Wellington's Anglo-allied army and Blücher's Prussians, beating the Prussians at Ligny while Ney held Wellington at Quatre Bras; two days later the allies joined to defeat him at Waterloo, while Grouchy fought the Prussian rearguard at Wavre.",
  },
  // Still to come, from Black Powder's Into the Valley of Death
  {
    id: "crimean-war",
    supplements: ["into-the-valley-of-death"],
    name: "The Crimean War",
    dates: "1854–1856",
    art: {
      src: "/art/robert-gibb-the-thin-red-line-960.jpg",
      title: "The Thin Red Line",
      artist: "Robert Gibb",
      date: "1881",
      page: "https://commons.wikimedia.org/wiki/File:Robert_Gibb_-_The_Thin_Red_Line.jpg",
    },
    sides: [
      {
        name: "Britain, France, the Ottoman Empire and Sardinia",
        flags: [
          { name: "Britain", src: "/flags/britain.svg" },
          { name: "France", src: "/flags/france.svg" },
          { name: "Ottoman Empire", src: "/flags/ottoman-empire.svg" },
          // No Sardinian flag drawn yet, so its name stands in for one
          { name: "Sardinia" },
        ],
      },
      { name: "Russia", flags: [{ name: "Russia", src: "/flags/russia.svg" }] },
    ],
    summary:
      "Britain and France went to war to stop Russia carving up the Ottoman Empire, and landed in the Crimea to take Sevastopol. They won at the Alma, held Balaclava, where the Light Brigade made its charge, and Inkerman, then sat down to a year's siege through a terrible winter, until the French stormed the Malakoff and the Russians gave up the city.",
  },
  // Still to come, from Glory Hallelujah!: its points lists, for each side by theatre and year, aren't written yet
  {
    id: "american-civil-war",
    supplements: ["glory-hallelujah"],
    name: "The American Civil War",
    dates: "1861–1865",
    art: {
      src: "/art/thure-de-thulstrup-l-prang-and-co-battle-of-gettysburg-restoration-by-adam-cuerden-960.jpg",
      title: "Battle of Gettysburg",
      artist: "Thure de Thulstrup",
      date: "1887",
      page: "https://commons.wikimedia.org/wiki/File:Thure_de_Thulstrup_-_L._Prang_and_Co._-_Battle_of_Gettysburg_-_Restoration_by_Adam_Cuerden.jpg",
      // Trim the print's margin and its caption
      crop: [3.6, 5, 3.6, 10],
    },
    sides: [
      { name: "The Union", flags: [{ name: "United States", src: "/flags/usa-1861.svg" }] },
      { name: "The Confederacy", flags: [{ name: "Confederate States", src: "/flags/csa-1861.svg" }] },
    ],
    summary:
      "The Southern states left the Union and for four years the Federal and Confederate armies fought across the continent: in the East between Washington and Richmond, from First Manassas through Antietam and Gettysburg to Appomattox, and in the West along the great rivers, from Shiloh and Vicksburg to Chattanooga and Sherman's march through Georgia.",
  },
  // Zulu!'s scenarios and the rest of the war, on its lists built from those scenarios' stats
  {
    id: "anglo-zulu-war",
    supplements: ["zulu"],
    name: "The Anglo-Zulu War",
    dates: "January–July 1879",
    art: {
      src: "/art/alphonse-de-neuville-the-defence-of-rorke-s-drift-1879-google-art-project-960.jpg",
      title: "The Defence of Rorke's Drift",
      artist: "Alphonse de Neuville",
      date: "1880",
      page: "https://commons.wikimedia.org/wiki/File:Alphonse_de_Neuville_-_The_defence_of_Rorke%27s_Drift_1879_-_Google_Art_Project.jpg",
    },
    sides: [
      { name: "Britain", flags: [{ name: "Britain", src: "/flags/britain.svg" }] },
      // The Zulu Kingdom flew no flag, so a war shield and spear stand in for one
      { name: "The Zulu Kingdom", flags: [{ name: "Zulu Kingdom", src: "/flags/zulu-shield.svg" }] },
    ],
    summary:
      "Lord Chelmsford's columns crossed into Zululand to break King Cetshwayo's kingdom. The impis destroyed the camp at Isandlwana and attacked the mission station at Rorke's Drift through the night; Wood's column was routed at Hlobane but held its laager at Khambula the next day, and after Gingindlovu the British came back and burned the royal kraal at Ulundi.",
  },
  // Blood on the Nile's scenarios' forces are on its lists, built from those scenarios' stats
  {
    id: "egypt-sudan",
    supplements: ["blood-on-the-nile"],
    name: "Egypt and the Sudan",
    dates: "1882–1898",
    // The khaki of the Sudan campaigns rather than Tel-el-Kebir's redcoats
    art: {
      src: "/art/battle-of-abu-klea-william-barnes-wollen-960.jpg",
      title: "The Battle of Abu Klea",
      artist: "William Barnes Wollen",
      date: "1896",
      page: "https://commons.wikimedia.org/wiki/File:Battle_of_Abu_Klea,_William_Barnes_Wollen.jpg",
    },
    sides: [
      {
        name: "Britain and the Khedive's Egypt",
        flags: [
          { name: "Britain", src: "/flags/britain.svg" },
          { name: "Khedivate of Egypt", src: "/flags/egypt-khedivate.svg" },
        ],
      },
      // Urabi's rebels fought under no flag of their own, so his name stands in for one; the Mahdists under the
      // banners of the ansar
      {
        name: "Urabi's army and the Mahdist State",
        flags: [{ name: "Urabi's army" }, { name: "Mahdist State", src: "/flags/mahdist-banner.svg" }],
      },
    ],
    summary:
      "Wolseley crushed Urabi Pasha's revolt at Tel-el-Kebir and Britain took Egypt in hand, only to inherit the Sudan's rising under the Mahdi. Hicks Pasha's army was lost at Shaikan and Baker's at El Teb; the Desert Column fought through at Abu Klea too late to save Gordon at Khartoum, and Kitchener came back to destroy the Khalifa's army at Omdurman.",
  },
];

// Each campaign with its chief commanders' portraits, written by scripts/forces/commanders.py
// Campaigns hidden until they're ready to show (paintings and forces still to come), with their battles; their
// data stays here. Remove an id to show it.
const HIDDEN_CAMPAIGNS = new Set([
  "ulm-austerlitz-1805",
  "jena-1806",
  "poland-1807",
  "danube-1809",
]);

/** The preview a campaign is in: that of the supplements written for it, when they're all in the same one */
function campaignPreview(c: HistoricalCampaign): string | undefined {
  const previews = [...new Set((c.supplements ?? []).map((id) => previewOf(id)))];
  return previews.length === 1 ? previews[0] : undefined;
}

/**
 * Every campaign with a page, those in private preview (Egypt, from Blood in the Sands) included: their pages are
 * built, but they're only listed for a visitor who has unlocked the preview (lib/preview.ts)
 */
export const everyCampaign: HistoricalCampaign[] = allCampaigns.filter((c) => !HIDDEN_CAMPAIGNS.has(c.id)).map((c) => {
  const preview = campaignPreview(c);
  return {
    ...c,
    commanders: (campaignCommanders as Record<string, HistoricalCampaign["commanders"]>)[c.id],
    ...(preview ? { preview } : {}),
  };
});

/** The campaigns listed for everyone: in Historical forces, on the home page, in search and the sitemap */
export const campaigns: HistoricalCampaign[] = everyCampaign.filter((c) => !c.preview);

/**
 * The eras the Historical forces page groups its campaigns into, in order, each with the campaigns it shows (a
 * hidden campaign is left out until it's shown). Every shown campaign must be in one.
 */
const allEras: HistoricalEra[] = [
  {
    id: "ancient-world",
    name: "The Ancient World",
    years: "280–50 BC",
    summary: "Phalanxes, elephants and legions: Pyrrhus of Epirus against Rome and Carthage, and Caesar's conquest of Gaul.",
    campaignIds: ["pyrrhic-wars", "gallic-wars"],
  },
  {
    id: "middle-ages",
    name: "The Middle Ages",
    years: "c. 410–1487",
    summary: "Shield walls and longbows: the Britons against the Saxons in the age of Arthur, and York against Lancaster for the English crown.",
    campaignIds: ["arthurian-britain", "wars-of-the-roses"],
  },
  {
    id: "age-of-pike-and-shot",
    name: "The Age of Pike and Shot",
    years: "1639–1651",
    summary: "Pike blocks, musketeers and charging horse: King against Parliament, Covenanters and Confederates across England, Scotland and Ireland.",
    campaignIds: ["british-civil-wars"],
  },
  {
    id: "age-of-kings",
    name: "The Age of Kings",
    years: "1700–1763",
    summary: "Linear armies of kings and empresses: Marlborough and Charles XII, Frederick the Great and Saxe, the Forty-Five, and the struggle for America and India.",
    campaignIds: ["spanish-succession", "great-northern-war", "austrian-succession", "jacobite-rising", "seven-years-war", "french-indian-war", "wars-in-india"],
  },
  {
    id: "age-of-revolution",
    name: "The Age of Revolution",
    years: "1775–1783",
    summary: "Redcoats, Hessians and Loyalists against Continentals, militia and their French allies in the war that made the United States.",
    campaignIds: ["american-revolution"],
  },
  {
    id: "napoleonic-wars",
    name: "The Napoleonic Wars",
    years: "1805–1815",
    yearsWith: { "egypt-1798": "1798–1815" },
    summary: "Napoleon's Grande Armée and the coalitions raised against it, from Spain and Russia to Leipzig, the defence of France and Waterloo.",
    campaignIds: ["egypt-1798", "ulm-austerlitz-1805", "jena-1806", "poland-1807", "danube-1809", "peninsular-war", "russia-1812", "liberation-1813", "france-1814", "hundred-days"],
  },
  {
    id: "later-nineteenth-century",
    name: "The Later Nineteenth Century",
    years: "1854–1898",
    summary: "Rifled muskets, breech-loaders and the first machine guns: the siege of Sevastopol, the Union and the Confederacy across America, and Britain's wars with the Zulu Kingdom, Egypt and the Mahdists.",
    campaignIds: ["crimean-war", "american-civil-war", "anglo-zulu-war", "egypt-sudan"],
  },
];

/** The eras with campaigns to show, each with them in order */
/** The eras, each with its campaigns, those in preview included: the page leaves those out unless they're unlocked */
export const eras: (HistoricalEra & { campaigns: HistoricalCampaign[] })[] = allEras
  .map((e) => ({ ...e, campaigns: everyCampaign.filter((c) => e.campaignIds.includes(c.id)) }))
  .filter((e) => e.campaigns.length > 0);

// Every battle, in the order fought: those with forces written, and those still to come (planned.ts)
const allBattles: HistoricalBattle[] = [
  // The Pyrrhic Wars
  heraclea as HistoricalBattle,
  asculum as HistoricalBattle,
  lilybaeum as HistoricalBattle,
  beneventum as HistoricalBattle,
  aous as HistoricalBattle,
  sparta as HistoricalBattle,
  argos as HistoricalBattle,
  // Caesar's Gallic Wars
  arar as HistoricalBattle,
  bibracte as HistoricalBattle,
  vosges as HistoricalBattle,
  axona as HistoricalBattle,
  sabis as HistoricalBattle,
  britain55 as HistoricalBattle,
  britain54 as HistoricalBattle,
  atuatuca as HistoricalBattle,
  avaricum as HistoricalBattle,
  gergovia as HistoricalBattle,
  lutetia as HistoricalBattle,
  alesia as HistoricalBattle,
  uxellodunum as HistoricalBattle,
  // Arthurian Britain
  alleluia as HistoricalBattle,
  aylesford as HistoricalBattle,
  crayford as HistoricalBattle,
  pevensey as HistoricalBattle,
  badon as HistoricalBattle,
  charford as HistoricalBattle,
  camlann as HistoricalBattle,
  // The Wars of the Roses
  stAlbans1455 as HistoricalBattle,
  bloreHeath as HistoricalBattle,
  northampton as HistoricalBattle,
  wakefield,
  mortimersCross as HistoricalBattle,
  stAlbans1461 as HistoricalBattle,
  towton as HistoricalBattle,
  hedgeleyMoor as HistoricalBattle,
  hexham as HistoricalBattle,
  edgcote as HistoricalBattle,
  losecoatField,
  barnet as HistoricalBattle,
  tewkesbury as HistoricalBattle,
  bosworth as HistoricalBattle,
  stokeField as HistoricalBattle,
  // The British Civil Wars
  newburn as HistoricalBattle,
  powickBridge as HistoricalBattle,
  edgehill as HistoricalBattle,
  braddockDown as HistoricalBattle,
  hoptonHeath as HistoricalBattle,
  stratton as HistoricalBattle,
  chalgroveField as HistoricalBattle,
  adwaltonMoor as HistoricalBattle,
  lansdown as HistoricalBattle,
  roundwayDown as HistoricalBattle,
  bristol1643 as HistoricalBattle,
  gloucester1643 as HistoricalBattle,
  newbury1643 as HistoricalBattle,
  winceby as HistoricalBattle,
  nantwich as HistoricalBattle,
  cheriton as HistoricalBattle,
  cropredyBridge as HistoricalBattle,
  marstonMoor as HistoricalBattle,
  lostwithiel as HistoricalBattle,
  tippermuir as HistoricalBattle,
  aberdeen1644 as HistoricalBattle,
  newbury1644 as HistoricalBattle,
  inverlochy as HistoricalBattle,
  auldearn as HistoricalBattle,
  naseby as HistoricalBattle,
  alford as HistoricalBattle,
  langport as HistoricalBattle,
  kilsyth as HistoricalBattle,
  philiphaugh as HistoricalBattle,
  rowtonHeath as HistoricalBattle,
  stowOnTheWold as HistoricalBattle,
  benburb as HistoricalBattle,
  dungansHill as HistoricalBattle,
  stFagans as HistoricalBattle,
  colchester1648 as HistoricalBattle,
  preston1648 as HistoricalBattle,
  rathmines as HistoricalBattle,
  drogheda as HistoricalBattle,
  carbisdale as HistoricalBattle,
  dunbar1650 as HistoricalBattle,
  inverkeithing as HistoricalBattle,
  worcester1651 as HistoricalBattle,
  // The War of the Spanish Succession
  chiari as HistoricalBattle,
  luzzara as HistoricalBattle,
  friedlingen as HistoricalBattle,
  vigoBay as HistoricalBattle,
  hochstadt1703 as HistoricalBattle,
  schellenberg as HistoricalBattle,
  blenheim as HistoricalBattle,
  malaga1704 as HistoricalBattle,
  cassano1705 as HistoricalBattle,
  calcinato as HistoricalBattle,
  ramillies as HistoricalBattle,
  turin as HistoricalBattle,
  almansa as HistoricalBattle,
  oudenarde as HistoricalBattle,
  wynendael as HistoricalBattle,
  malplaquet as HistoricalBattle,
  saragossa1710 as HistoricalBattle,
  brihuega as HistoricalBattle,
  villaviciosa as HistoricalBattle,
  denain as HistoricalBattle,
  // The Great Northern War
  narva as HistoricalBattle,
  duna as HistoricalBattle,
  erastfer as HistoricalBattle,
  kliszow as HistoricalBattle,
  hummelshof as HistoricalBattle,
  noteborg,
  saladen as HistoricalBattle,
  pultusk1703 as HistoricalBattle,
  thorn1703,
  narva1704,
  jakobstadt as HistoricalBattle,
  poniec as HistoricalBattle,
  gemauerthof as HistoricalBattle,
  warsaw1705 as HistoricalBattle,
  fraustadt as HistoricalBattle,
  kalisz as HistoricalBattle,
  holowczyn as HistoricalBattle,
  malatitze as HistoricalBattle,
  lesnaya as HistoricalBattle,
  veprik as HistoricalBattle,
  poltava as HistoricalBattle,
  perevolochna,
  riga1710,
  helsingborg as HistoricalBattle,
  viborg1710,
  gadebusch as HistoricalBattle,
  bender,
  tonning1713,
  palkane as HistoricalBattle,
  napue as HistoricalBattle,
  stresow as HistoricalBattle,
  stralsund1715,
  fredriksten,
  // The War of the Austrian Succession
  mollwitz as HistoricalBattle,
  chotusitz,
  dettingen as HistoricalBattle,
  fontenoy as HistoricalBattle,
  hohenfriedberg,
  soor as HistoricalBattle,
  kesselsdorf,
  rocoux as HistoricalBattle,
  lauffeld as HistoricalBattle,
  // The Seven Years' War in Europe
  minorca1756 as HistoricalBattle,
  lobositz as HistoricalBattle,
  prague as HistoricalBattle,
  kolin as HistoricalBattle,
  hastenbeck as HistoricalBattle,
  grossJagersdorf as HistoricalBattle,
  rossbach as HistoricalBattle,
  breslau as HistoricalBattle,
  leuthen as HistoricalBattle,
  // The Jacobite Rising
  ruthven1745,
  prestonpans as HistoricalBattle,
  carlisle1745,
  cliftonMoor as HistoricalBattle,
  inverurie as HistoricalBattle,
  carlisle1745b,
  stirling1746,
  falkirkMuir as HistoricalBattle,
  inverness1746,
  fortAugustus1746,
  blairCastle,
  fortWilliam,
  culloden as HistoricalBattle,
  // The American War of Independence
  bunkerHill as HistoricalBattle,
  longIsland as HistoricalBattle,
  chattertonsHill as HistoricalBattle,
  trenton as HistoricalBattle,
  princeton as HistoricalBattle,
  hubbardton as HistoricalBattle,
  bennington as HistoricalBattle,
  brandywine as HistoricalBattle,
  freemansFarm as HistoricalBattle,
  germantown as HistoricalBattle,
  bemisHeights as HistoricalBattle,
  monmouth as HistoricalBattle,
  newport as HistoricalBattle,
  briarCreek as HistoricalBattle,
  hangingRock as HistoricalBattle,
  camden as HistoricalBattle,
  kingsMountain as HistoricalBattle,
  cowpens as HistoricalBattle,
  weitzelsMill as HistoricalBattle,
  guilfordCourthouse as HistoricalBattle,
  spencersOrdinary as HistoricalBattle,
  eutawSprings as HistoricalBattle,
  gloucesterPoint as HistoricalBattle,
  yorktownRedoubts as HistoricalBattle,
  // The Campaign in Egypt and Syria
  pyramids as HistoricalBattle,
  nile as HistoricalBattle,
  mountTabor as HistoricalBattle,
  abukir1799 as HistoricalBattle,
  canopus as HistoricalBattle,
  // The Ulm and Austerlitz Campaign
  wertingen,
  haslach,
  elchingen,
  ulm,
  amstetten,
  durenstein,
  schongrabern,
  austerlitz,
  // The Jena Campaign
  schleiz,
  saalfeld,
  jena,
  auerstedt,
  halle,
  prenzlau,
  lubeck,
  // The Polish Campaign
  czarnowo,
  pultusk,
  golymin,
  mohrungen,
  eylau,
  ostroleka,
  danzig1807,
  guttstadt,
  heilsberg,
  friedland,
  // The Danube Campaign
  teugenHausen,
  abensberg,
  landshut,
  eckmuhl,
  regensburg,
  neumarkt,
  ebelsberg,
  aspernEssling,
  raab,
  wagram,
  znaim,
  // The Peninsular War
  saragossa,
  medinaDeRioseco as HistoricalBattle,
  bailen as HistoricalBattle,
  rolica as HistoricalBattle,
  vimeiro as HistoricalBattle,
  somosierra,
  saragossa2,
  corunna as HistoricalBattle,
  gerona,
  talavera as HistoricalBattle,
  ocana,
  almeida,
  bussaco as HistoricalBattle,
  fuentesDeOnoro as HistoricalBattle,
  tarragona,
  albuera as HistoricalBattle,
  ciudadRodrigo,
  badajoz,
  salamanca as HistoricalBattle,
  burgos,
  vitoria as HistoricalBattle,
  pamplona,
  sanSebastian,
  sorauren as HistoricalBattle,
  nivelle,
  orthez as HistoricalBattle,
  toulouse,
  // The Russian Campaign
  mir as HistoricalBattle,
  romanov as HistoricalBattle,
  eckau as HistoricalBattle,
  saltanovka as HistoricalBattle,
  ostrovno as HistoricalBattle,
  kobrin as HistoricalBattle,
  klyastitsy as HistoricalBattle,
  gorodechno as HistoricalBattle,
  smolensk as HistoricalBattle,
  polotsk as HistoricalBattle,
  valutino as HistoricalBattle,
  dahlenkirchen as HistoricalBattle,
  borodino as HistoricalBattle,
  mesoten as HistoricalBattle,
  tarutino as HistoricalBattle,
  polotsk2 as HistoricalBattle,
  maloyaroslavets as HistoricalBattle,
  vyazma as HistoricalBattle,
  krasnoi as HistoricalBattle,
  berezina as HistoricalBattle,
  // The War of Liberation
  danzig,
  luneburg as HistoricalBattle,
  mockern as HistoricalBattle,
  rippach as HistoricalBattle,
  lutzen as HistoricalBattle,
  bautzen as HistoricalBattle,
  reichenbach as HistoricalBattle,
  haynau as HistoricalBattle,
  luckau as HistoricalBattle,
  kitzen as HistoricalBattle,
  lowenberg as HistoricalBattle,
  grossbeeren as HistoricalBattle,
  goldberg as HistoricalBattle,
  katzbach as HistoricalBattle,
  dresden as HistoricalBattle,
  hagelberg as HistoricalBattle,
  plagwitz as HistoricalBattle,
  kulm as HistoricalBattle,
  dennewitz as HistoricalBattle,
  gohrde as HistoricalBattle,
  altenburg as HistoricalBattle,
  wartenburg as HistoricalBattle,
  liebertwolkwitz as HistoricalBattle,
  mockernLeipzig as HistoricalBattle,
  leipzig as HistoricalBattle,
  torgau,
  hanau as HistoricalBattle,
  hamburg,
  sehested,
  // The Campaign in France
  brienne as HistoricalBattle,
  laRothiere as HistoricalBattle,
  champaubert as HistoricalBattle,
  montmirail as HistoricalBattle,
  chateauThierry as HistoricalBattle,
  vauchamps as HistoricalBattle,
  mormant as HistoricalBattle,
  montereau as HistoricalBattle,
  barSurAube as HistoricalBattle,
  laubressel as HistoricalBattle,
  soissons,
  craonne as HistoricalBattle,
  laon as HistoricalBattle,
  reims as HistoricalBattle,
  limonest as HistoricalBattle,
  arcis as HistoricalBattle,
  fereChampenoise as HistoricalBattle,
  saintDizier as HistoricalBattle,
  paris as HistoricalBattle,
  // The Hundred Days
  ligny as HistoricalBattle,
  quatreBras as HistoricalBattle,
  waterloo as HistoricalBattle,
  wavre as HistoricalBattle,
  // The American Civil War
  firstBullRun as HistoricalBattle,
  wilsonsCreek as HistoricalBattle,
  millSprings as HistoricalBattle,
  fortDonelson as HistoricalBattle,
  peaRidge as HistoricalBattle,
  hamptonRoads as HistoricalBattle,
  kernstown as HistoricalBattle,
  shiloh as HistoricalBattle,
  fortsJacksonStPhilip as HistoricalBattle,
  firstWinchester as HistoricalBattle,
  sevenPines as HistoricalBattle,
  crossKeysPortRepublic as HistoricalBattle,
  gainesMill as HistoricalBattle,
  malvernHill as HistoricalBattle,
  cedarMountain as HistoricalBattle,
  secondManassas as HistoricalBattle,
  antietam as HistoricalBattle,
  corinth as HistoricalBattle,
  perryville as HistoricalBattle,
  fredericksburg as HistoricalBattle,
  stonesRiver as HistoricalBattle,
  chancellorsville as HistoricalBattle,
  championHill as HistoricalBattle,
  vicksburg as HistoricalBattle,
  brandyStation as HistoricalBattle,
  gettysburg,
  fortWagner as HistoricalBattle,
  chickamauga,
  chattanooga,
  wilderness,
  spotsylvania,
  resaca,
  newMarket as HistoricalBattle,
  coldHarbor,
  kennesawMountain,
  monocacy as HistoricalBattle,
  peachtreeCreek,
  atlanta,
  crater,
  mobileBay as HistoricalBattle,
  cedarCreek,
  franklin,
  nashville,
  bentonville,
  fiveForks as HistoricalBattle,
  sailorsCreek as HistoricalBattle,
  appomattox as HistoricalBattle,
  // The Crimean War
  alma,
  balaclava,
  inkerman,
  eupatoria,
  chernaya,
  malakoff,
  // The Anglo-Zulu War
  sihayosKraal as HistoricalBattle,
  zungwiniMountain as HistoricalBattle,
  nyezane as HistoricalBattle,
  isandlwana as HistoricalBattle,
  rorkesDrift as HistoricalBattle,
  eshowe as HistoricalBattle,
  intombe as HistoricalBattle,
  hlobane as HistoricalBattle,
  khambula as HistoricalBattle,
  gingindlovu as HistoricalBattle,
  zungeniMountain as HistoricalBattle,
  ulundi as HistoricalBattle,
  // Egypt and the Sudan
  telElKebir as HistoricalBattle,
  shaikan as HistoricalBattle,
  firstElTeb as HistoricalBattle,
  secondElTeb as HistoricalBattle,
  abuKlea as HistoricalBattle,
  khartoum as HistoricalBattle,
  omdurman as HistoricalBattle,
];

const schedule = allBattles.filter((b) => !HIDDEN_CAMPAIGNS.has(b.campaign));

// Only the forces whose army lists this build has (an archived list's are left out)
const shown = schedule.map((b) => ({ ...b, forces: b.forces.filter((f) => getNation(f.nationId)) }));

const previewCampaigns = new Set(everyCampaign.filter((c) => c.preview).map((c) => c.id));

/** The battles with a page of their own, those of campaigns in preview included: those with forces to open, and
 *  those whose forces are all still to come but whose order of battle is written */
export const everyBattle: HistoricalBattle[] = shown.filter((b) => b.forces.length > 0 || (b.toCome?.length ?? 0) > 0);

/** The battles with a page, listed for everyone: not those of a campaign in preview */
export const battles: HistoricalBattle[] = everyBattle.filter((b) => !previewCampaigns.has(b.campaign));

/** A campaign's battles in order, those still to come (with no forces yet) among them */
export function scheduleIn(campaignId: string): HistoricalBattle[] {
  return shown.filter((b) => b.campaign === campaignId);
}

/** A battle still to come: in its campaign's list, without forces, forces to come or a page yet (a sea battle,
 *  linked to on Fleet Ledger, isn't to come) */
export function isPlanned(battle: HistoricalBattle): boolean {
  return !battle.fleet && battle.forces.length === 0 && (battle.toCome?.length ?? 0) === 0;
}

/** The rule set a campaign's forces are built for: that of the supplements written for it (Black Powder when it has none) */
export function campaignRuleset(c: Pick<HistoricalCampaign, "supplements">): Ruleset {
  const books = (c.supplements ?? []).map((id) => getSupplement(id) ?? upcomingSupplements.find((u) => u.id === id));
  return getRuleset(books.find(Boolean)?.ruleset);
}

/** A campaign by id, one in preview included (its pages check the visitor has unlocked it) */
export function getCampaign(id: string): HistoricalCampaign | undefined {
  return everyCampaign.find((c) => c.id === id);
}

/**
 * The campaigns with battles to list, forces or not, each with a page of its own; the rest are still to come. Those
 * listed for everyone, or with `previews`, those in preview too (for building their pages)
 */
export function campaignsWithBattles(previews = false): HistoricalCampaign[] {
  return (previews ? everyCampaign : campaigns).filter((c) => scheduleIn(c.id).length > 0);
}

/** A campaign's battles, in the order they were fought */
export function battlesIn(campaignId: string): HistoricalBattle[] {
  return everyBattle.filter((b) => b.campaign === campaignId);
}

/** What a campaign's card shows, small enough for the home page to be sent without the battles */
export type CampaignSummary = Pick<HistoricalCampaign, "id" | "art" | "name" | "dates" | "subtitle" | "summary" | "sides"> & {
  /** The supplements that cover it, by name */
  books: CampaignBook[];
  /** Its forces, across every battle written so far */
  forces: number;
  /** No battles listed yet, so the card has no link and says it's coming */
  soon: boolean;
};

/** A supplement named as covering a campaign; community ones (fan-made) are marked as such where it's named */
export interface CampaignBook {
  /** The supplement's id, for a link to its page */
  id: string;
  name: string;
  community?: boolean;
  /** Not out yet, so it has no page to link to */
  soon?: boolean;
}

/** The supplements that cover a campaign: those written for it, then those its forces' army lists are from */
export function campaignSupplements(
  c: HistoricalCampaign
): { id: string; name: string; soon: boolean; community?: boolean }[] {
  const ids = [
    ...(c.supplements ?? []),
    ...battlesIn(c.id).flatMap((b) => b.forces.map((f) => getNation(f.nationId)?.supplementId ?? "")),
  ];
  return [...new Set(ids)].flatMap((id): { id: string; name: string; soon: boolean; community?: boolean }[] => {
    const s = getSupplement(id);
    if (s) return [{ id, name: s.name, soon: false, ...(s.community ? { community: true } : {}) }];
    const upcoming = upcomingSupplements.find((u) => u.id === id);
    return upcoming ? [{ id, name: upcoming.name, soon: true }] : [];
  });
}

/** The supplements that cover a campaign, by name, with whether each is a community one */
export function campaignBooks(c: HistoricalCampaign): CampaignBook[] {
  return campaignSupplements(c).map((s) => ({
    id: s.id,
    name: s.name,
    ...(s.community ? { community: true } : {}),
    ...(s.soon ? { soon: true } : {}),
  }));
}

export function campaignSummary(c: HistoricalCampaign): CampaignSummary {
  const fought = battlesIn(c.id);
  return {
    id: c.id,
    art: c.art,
    name: c.name,
    dates: c.dates,
    subtitle: c.subtitle,
    summary: c.summary,
    sides: c.sides,
    books: campaignBooks(c),
    forces: fought.reduce((n, b) => n + b.forces.length, 0),
    soon: fought.length === 0 && scheduleIn(c.id).length === 0,
  };
}

/** A campaign's battle, or undefined when it has no such battle */
export function getBattle(campaignId: string, battleId: string): HistoricalBattle | undefined {
  return battlesIn(campaignId).find((b) => b.id === battleId);
}

export function getForce(id: string): HistoricalForce | undefined {
  for (const b of everyBattle) {
    const force = b.forces.find((f) => f.id === id);
    if (force) return force;
  }
  return undefined;
}

export function battleOf(forceId: string): HistoricalBattle | undefined {
  return everyBattle.find((b) => b.forces.some((f) => f.id === forceId));
}

/** One army list's historical forces, with their battles */
export function forcesFor(nationId: string): { battle: HistoricalBattle; force: HistoricalForce }[] {
  return everyBattle.flatMap((battle) =>
    battle.forces.filter((f) => f.nationId === nationId).map((force) => ({ battle, force }))
  );
}
