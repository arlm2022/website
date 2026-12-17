# Pokalwand (vorerst von der Startseite genommen)

Stand 17.12.2026. Kommt zurück, sobald die Angaben zu jedem Preis vorliegen
(Team, Kategorie, Altersgruppe, Ort, evtl. Foto). Dieser Ordner wird nicht veröffentlicht.

Einbauen: HTML-Block in `index.html` bzw. `zh/index.html` im Bereich `#wettbewerbe`
direkt nach `<ul class="score">…</ul>` einfügen, CSS vor `/* Join: yellow` in `css/site.css`.

## Beschreibung (aus DESIGN.md)

**奖杯墙** `.wall`：放在比赛区（黑底）里，在成绩数字下面；它取代了原来的年份时间线（成绩只在这里和成绩数字里出现一次，不要再加时间线）。按年份分组（`h4` 黄字），每个奖项一张深灰卡片，白色边框。卡片上有一枚 64px 圆形奖牌，奖牌上方是绶带：一等奖 `gold` 用黄色，二等奖 `silver` 用浅灰，总决赛 `final` 用白色，绶带是德国国旗三色。卡片用原生 `<details>`，不需要 JS：点开后显示队名、项目、组别、地点；展开的卡片边框变黄。还不知道的信息写 `<i class="tbd">folgt</i>` / `待补充`，显示为灰字。

补充奖项时，在 `index.html` 和 `zh/index.html` 里同时改，HTML 注释里有一份条目模板。新的一年就在最上面加一个 `<h4>` 和一个 `<ul class="trophies">`。

## CSS

```css
/* Trophy wall (arena): one medal per prize, <details> opens the facts, works without JS */
.arena .sub { color: #fff; }
.wall-hint { color: #d6d6d6; margin: 0 0 8px; }
.wall h4 { color: var(--yellow); font-size: 24px; font-weight: 900; margin: 28px 0 12px; }
.trophies { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(146px, 1fr)); gap: 14px; align-items: start; }
.trophies details { background: #232323; border: 3px solid #fff; border-radius: var(--r); }
.trophies details[open] { border-color: var(--yellow); }
.trophies summary {
  list-style: none; cursor: pointer; display: grid; justify-items: center; text-align: center; gap: 2px;
  padding: 18px 12px 14px; border-radius: 13px; min-height: 44px;
}
.trophies summary::-webkit-details-marker { display: none; }
.trophies summary:hover b { text-decoration: underline; }
.trophies summary:focus-visible { outline: 3px solid var(--yellow); outline-offset: 3px; }
.trophies summary b { font-size: 18px; font-weight: 900; color: #fff; }
.trophies summary > span:last-child { font-size: 14px; color: #cfcfcf; line-height: 1.35; }
.medal {
  position: relative; display: grid; place-items: center; width: 64px; height: 64px; margin: 22px 0 8px;
  border-radius: 50%; border: 3px solid var(--ink); box-shadow: 0 0 0 3px #fff;
  font-size: 26px; font-weight: 900; color: var(--ink); background: var(--yellow);
}
.medal::before { /* ribbon */
  content: ""; position: absolute; left: 50%; bottom: calc(100% + 3px); width: 34px; height: 24px; transform: translateX(-50%);
  background: linear-gradient(90deg, var(--blue) 0 50%, var(--red) 50%);
  clip-path: polygon(0 0, 100% 0, 75% 100%, 25% 100%);
}
.silver .medal { background: #cfd4db; }
.final .medal { background: var(--paper); font-size: 22px; }
.final .medal::before { background: linear-gradient(90deg, #000 0 33%, var(--red) 33% 66%, var(--yellow) 66%); }
.trophies dl { margin: 0; padding: 0 14px 14px; font-size: 14px; }
.trophies dl div { display: flex; justify-content: space-between; gap: 8px; padding: 6px 0; border-top: 1px solid #444; }
.trophies dt { color: #bdbdbd; flex: none; }
.trophies dd { margin: 0; text-align: right; font-weight: 700; color: #fff; }
.trophies .tbd { font-style: normal; font-weight: 600; color: #8d8d8d; }
```

## HTML Deutsch

```html
    <h3 class="sub">Unsere Pokalwand</h3>
    <p class="wall-hint">Tippe auf eine Medaille, um mehr zu sehen.</p>
    <!-- Vorlage für einen Eintrag: Klasse gold (1. Preis), silver (2. Preis) oder final (Finale).
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>…</b><span>…</span></summary>
          <dl> <div><dt>…</dt><dd>…</dd></div> … </dl>
        </details></li>
    -->
    <div class="wall">
      <h4>2026</h4>
      <ul class="trophies">
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>1. Preis</b><span>Regionalwettbewerb 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd>Kleines Pferd</dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd>Junior</dd></div>
            <div><dt>Ort</dt><dd>Ottobrunn</dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>1. Preis</b><span>Regionalwettbewerb 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>1. Preis</b><span>Regionalwettbewerb 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>1. Preis</b><span>Regionalwettbewerb 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>1. Preis</b><span>Regionalwettbewerb 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>1. Preis</b><span>Regionalwettbewerb 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
        <li class="silver"><details>
          <summary><span class="medal" aria-hidden="true">2</span><b>2. Preis</b><span>Regionalwettbewerb 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
        <li class="final"><details>
          <summary><span class="medal" aria-hidden="true">22</span><b>Platz 22</b><span>Deutschlandfinale Trier 2026</span></summary>
          <dl>
            <div><dt>Team</dt><dd>Kleines Pferd</dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd>Junior</dd></div>
            <div><dt>Ort</dt><dd>Trier</dd></div>
          </dl>
        </details></li>
      </ul>
      <h4>2025</h4>
      <ul class="trophies">
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>1. Preis</b><span>Regionalwettbewerb 2025</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
        <li class="silver"><details>
          <summary><span class="medal" aria-hidden="true">2</span><b>2. Preis</b><span>Regionalwettbewerb 2025</span></summary>
          <dl>
            <div><dt>Team</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Kategorie</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Altersgruppe</dt><dd><i class="tbd">folgt</i></dd></div>
            <div><dt>Ort</dt><dd><i class="tbd">folgt</i></dd></div>
          </dl>
        </details></li>
      </ul>
    </div>
```

## HTML 中文

```html
    <h3 class="sub">奖杯墙</h3>
    <p class="wall-hint">点奖牌查看详情。</p>
    <!-- 条目模板：class 用 gold（一等奖）、silver（二等奖）或 final（总决赛）。
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>…</b><span>…</span></summary>
          <dl> <div><dt>…</dt><dd>…</dd></div> … </dl>
        </details></li>
    -->
    <div class="wall">
      <h4>2026</h4>
      <ul class="trophies">
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>一等奖</b><span>赛区赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd>小马（Kleines Pferd）</dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd>Junior</dd></div>
            <div><dt>地点</dt><dd>Ottobrunn</dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>一等奖</b><span>赛区赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>一等奖</b><span>赛区赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>一等奖</b><span>赛区赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>一等奖</b><span>赛区赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>一等奖</b><span>赛区赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
        <li class="silver"><details>
          <summary><span class="medal" aria-hidden="true">2</span><b>二等奖</b><span>赛区赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
        <li class="final"><details>
          <summary><span class="medal" aria-hidden="true">22</span><b>第 22 名</b><span>特里尔德国总决赛 2026</span></summary>
          <dl>
            <div><dt>队名</dt><dd>小马（Kleines Pferd）</dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd>Junior</dd></div>
            <div><dt>地点</dt><dd>Trier</dd></div>
          </dl>
        </details></li>
      </ul>
      <h4>2025</h4>
      <ul class="trophies">
        <li class="gold"><details>
          <summary><span class="medal" aria-hidden="true">1</span><b>一等奖</b><span>赛区赛 2025</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
        <li class="silver"><details>
          <summary><span class="medal" aria-hidden="true">2</span><b>二等奖</b><span>赛区赛 2025</span></summary>
          <dl>
            <div><dt>队名</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>项目</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>组别</dt><dd><i class="tbd">待补充</i></dd></div>
            <div><dt>地点</dt><dd><i class="tbd">待补充</i></dd></div>
          </dl>
        </details></li>
      </ul>
    </div>
```
