"use client";

import { IconAlertTriangle, IconBook2, IconListCheck } from "@tabler/icons-react";
import type { HistoricalArt } from "@/data/types";
import type { RosterSheet, SheetBrigade, SheetCommander, SheetUnit } from "@/lib/rosterSheet";
import type { StatColumn } from "@/data/rulesets";
import { unitsText } from "@/lib/points";
import { RegimentFlag } from "./RegimentFlag";

/** A round portrait, with the army's flag on its corner when given one, as the force cards have */
function Portrait({ art, flag, size }: { art: HistoricalArt; flag?: string; size: "lg" | "sm" }) {
  return (
    <span className="force-portrait sheet-portrait" data-size={size} data-arms={art.arms || undefined} title={`${art.title}, ${art.artist}`}>
      <img src={art.src} alt={`${art.title}, ${art.artist}`} style={{ objectPosition: art.focus ?? "50% 20%" }} />
      {flag && (
        <span className="force-portrait-flag">
          <img src={flag} alt="" />
        </span>
      )}
    </span>
  );
}

function StaffRating({ value, words }: { value: number; words: [string, string] }) {
  return (
    <span className="sheet-sr" data-staff-rating>
      <span className="sheet-sr-label">
        {words[0]}
        <br />
        {words[1]}
      </span>
      <span className="sheet-sr-value">{value}</span>
    </span>
  );
}

function CommanderRow({ c, ratingWords, noPoints }: { c: SheetCommander; ratingWords: [string, string]; noPoints?: boolean }) {
  // Beside a portrait with no rules under it, his post takes the second line, level with the picture
  const postBelow = !!c.portrait && c.special.length === 0 && !!c.post;
  return (
    <div className="sheet-commander">
      {c.portrait && <Portrait art={c.portrait} size="sm" />}
      <div className="sheet-commander-info">
        <div className="sheet-commander-name">
          <span aria-hidden>★ </span>
          {c.name}
          {c.post && !postBelow && <span className="sheet-dim"> · {c.post}</span>}
        </div>
        {postBelow && <div className="sheet-commander-post">{c.post}</div>}
        {c.special.length > 0 && <div className="sheet-rules">{c.special.join(", ")}</div>}
      </div>
      {c.staffRating !== undefined && <StaffRating value={c.staffRating} words={ratingWords} />}
      {/* A general who leads a division has his points counted there */}
      <span className="sheet-pts">{c.leads ? <span className="sheet-dim">with {c.leads}</span> : noPoints ? "" : `${c.points} pts`}</span>
    </div>
  );
}

function UnitRow({ u, stats, regiment, noPoints }: { u: SheetUnit; stats: StatColumn[]; regiment?: boolean; noPoints?: boolean }) {
  return (
    <tr className="sheet-unit" data-regiment={regiment || undefined} data-stats={stats.length}>
      <td className="sheet-unit-name">
        {/* Its regiment's flag, when it has one, in a column of its own beside both its lines */}
        <div className={u.flag ? "sheet-unit-flagged" : undefined}>
          {u.flag && <RegimentFlag src={u.flag} />}
          <div>
            <span className="sheet-unit-title">
              {u.qty > 1 ? `${u.qty}× ` : ""}
              {u.name}
            </span>
            {u.kind && <span className="sheet-dim"> · {u.kind}</span>}
            {u.attached && <span className="sheet-dim sheet-attached"> ({u.attached})</span>}
            {u.special.length > 0 && <div className="sheet-rules">{u.special.join(", ")}</div>}
          </div>
        </div>
      </td>
      <td className="sheet-unit-type">{u.type}</td>
      {stats.map(({ key, short, long }) => (
        <td key={key} className="sheet-stat" data-label={short} title={long}>
          {u.stats[key] || "—"}
        </td>
      ))}
      {!noPoints && <td className="sheet-unit-pts">{u.points}</td>}
    </tr>
  );
}

function BrigadeCard({
  b,
  stats,
  ratingWords,
  noPoints,
}: {
  b: SheetBrigade;
  stats: StatColumn[];
  ratingWords: [string, string];
  noPoints?: boolean;
}) {
  const units = b.groups.some((g) => g.units.length > 0);
  const rows = b.groups.reduce((n, g) => n + g.units.length + (g.label ? 1 : 0), 0);
  return (
    // A brigade that fits on a page is kept to one when printed
    <section className="sheet-card sheet-brigade" data-short={rows <= 14 || undefined}>
      <header className="sheet-card-head">
        <h3 className="sheet-card-title">
          {b.name}
          {b.type && <span className="sheet-dim sheet-card-type"> · {b.type}</span>}
        </h3>
        <span className="sheet-card-pts">{noPoints ? unitsText(b.units) : `${b.points} pts`}</span>
      </header>
      {b.commander && <CommanderRow c={b.commander} ratingWords={ratingWords} noPoints={noPoints} />}
      {b.historical.length > 0 && (
        <div className="brigade-historical sheet-historical">
          <span className="brigade-todos-label">As it fought:</span> {b.historical.join("; ")}
        </div>
      )}
      {units ? (
        <table className="sheet-units">
          <colgroup>
            <col />
            <col className="sheet-col-type" />
            {stats.map(({ key }) => (
              <col key={key} className="sheet-col-stat" />
            ))}
            {!noPoints && <col className="sheet-col-pts" />}
          </colgroup>
          <thead>
            <tr>
              <th>Unit</th>
              <th>Type</th>
              {stats.map(({ key, short, long }) => (
                <th key={key} className="sheet-stat" title={long}>
                  {short}
                </th>
              ))}
              {!noPoints && <th className="sheet-unit-pts">Pts</th>}
            </tr>
          </thead>
          {/* A tbody per regiment, so a printed page breaks between regiments rather than through one */}
          {b.groups.map((g, i) => (
            <tbody key={i}>
              {g.label && (
                <tr className="sheet-regiment">
                  <td colSpan={stats.length + 3}>{g.label}</td>
                </tr>
              )}
              {g.units.map((u, j) => (
                <UnitRow key={j} u={u} stats={stats} regiment={!!g.label} noPoints={noPoints} />
              ))}
            </tbody>
          ))}
        </table>
      ) : (
        <p className="sheet-empty">No units yet</p>
      )}
    </section>
  );
}

function Issues({ sheet }: { sheet: RosterSheet }) {
  const { errors, todos, historical } = sheet.issues;
  // Only what's out of the ordinary: a list within its limits says nothing
  if (errors.length + todos.length + historical.length === 0) return null;
  const block = (state: "error" | "todo" | "historical", title: string, items: string[], icon: React.ReactNode) =>
    items.length > 0 && (
      <div className="roster-status sheet-status" data-state={state}>
        <div className="sheet-status-title">
          {icon}
          <span>{title}</span>
        </div>
        <ul>
          {items.map((m, i) => (
            <li key={i}>{m}</li>
          ))}
        </ul>
      </div>
    );
  return (
    <>
      {block(
        "error",
        errors.length === 1 ? "1 thing to fix" : `${errors.length} things to fix`,
        errors,
        <IconAlertTriangle size={16} aria-hidden />
      )}
      {block("todo", "Still to add", todos, <IconListCheck size={16} aria-hidden />)}
      {block(
        "historical",
        historical.length === 1 ? "1 historical departure" : `${historical.length} historical departures`,
        historical,
        <IconBook2 size={16} aria-hidden />
      )}
    </>
  );
}

/** The roster laid out to read at the table, print or save: the view behind View roster, Print and Download PDF */
export function RosterSheetView({ sheet }: { sheet: RosterSheet }) {
  const rules = [
    { title: "Special rules", items: sheet.specialRules },
    { title: "Allied contingents", items: sheet.allies },
    { title: "Army notes", items: sheet.notes },
  ].filter((r) => r.items.length > 0);

  return (
    <div className="sheet">
      <header className="sheet-head">
        {sheet.portrait ? (
          <Portrait art={sheet.portrait} flag={sheet.flag} size="lg" />
        ) : (
          sheet.flag && (
            <span className="sheet-flag">
              <img src={sheet.flag} alt="" />
            </span>
          )
        )}
        <div className="sheet-head-text">
          <h2 className="sheet-title">{sheet.title}</h2>
          <div className="sheet-subtitle">{sheet.subtitle.join(" · ")}</div>
          {sheet.community && (
            <div className="sheet-community">
              <span className="sheet-community-badge">Community-made</span>
              <span>
                {sheet.community.author ? `List by ${sheet.community.author}` : "A fan-made list"}, not an official Warlord
                Games list
              </span>
            </div>
          )}
        </div>
        <div className="sheet-total-wrap">
          <span className="sheet-total">{sheet.size}</span>
          <span className="sheet-total-count">
            {sheet.brigadeCount} {sheet.brigadeWords[sheet.brigadeCount === 1 ? 0 : 1]}
          </span>
        </div>
      </header>

      {sheet.origin && (
        <div className="sheet-origin">
          <div className="sheet-origin-kicker">
            Historical force · {sheet.origin.battle}, {sheet.origin.date}
          </div>
          <div className="sheet-origin-name">
            {sheet.origin.force}
            {sheet.origin.formation && <span className="sheet-dim"> · {sheet.origin.formation}</span>}
          </div>
          <p className="sheet-origin-summary">{sheet.origin.summary}</p>
        </div>
      )}

      <div className="sheet-issues">
        <Issues sheet={sheet} />
      </div>

      {sheet.command.length > 0 && (
        <section className="sheet-card sheet-command">
          <header className="sheet-card-head">
            <h3 className="sheet-card-title">{sheet.commandTitle}</h3>
            {!sheet.noPoints && sheet.command.some((c) => !c.leads) && (
              <span className="sheet-card-pts">{sheet.commandPoints} pts</span>
            )}
          </header>
          {sheet.command.map((c, i) => (
            <CommanderRow key={i} c={c} ratingWords={sheet.ratingWords} noPoints={sheet.noPoints} />
          ))}
        </section>
      )}

      {sheet.brigades.map((b) => (
        <BrigadeCard key={b.key} b={b} stats={sheet.stats} ratingWords={sheet.ratingWords} noPoints={sheet.noPoints} />
      ))}

      {sheet.allyContingents.map((c) => (
        <section key={c.key} className="sheet-allies">
          <header className="sheet-allies-head">
            {c.flag && <img src={c.flag} alt="" className="sheet-allies-flag" />}
            <h3 className="sheet-card-title">{c.name}</h3>
            <span className="sheet-card-pts">{c.points} pts</span>
          </header>
          {c.brigades.map((b) => (
            <BrigadeCard key={b.key} b={b} stats={sheet.stats} ratingWords={sheet.ratingWords} noPoints={sheet.noPoints} />
          ))}
        </section>
      ))}

      <div className="sheet-foot">
        <span>
          {sheet.brigadeCount} {sheet.brigadeWords[sheet.brigadeCount === 1 ? 0 : 1]}
        </span>
        <span className="sheet-foot-total">{sheet.size} total</span>
      </div>

      {rules.length > 0 && (
        <div className="sheet-rules-block">
          {rules.map((r) => (
            <section key={r.title}>
              <h4>{r.title}</h4>
              <ul>
                {r.items.map((item, i) => (
                  <li key={i}>{item}</li>
                ))}
              </ul>
            </section>
          ))}
        </div>
      )}
    </div>
  );
}
