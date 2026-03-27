# Religion Panel Design

## Goal

Build a religion UI that feels like a statecraft system instead of a simple popup chain.
The panel should let the player understand five things at a glance:

- what the state religion is
- who currently speaks for the faith
- which doctrine line is active
- how far the current reform process has progressed
- which holy sites are controlled and what they unlock

## Best Entry Points

Primary entry:

- add a `Religion` button to the country panel politics or information area

Secondary entry:

- optional topbar shortcut with a small faith icon and one headline value such as religious authority

Do not start with a fully separate navigation category. A country-panel entry is safer and easier to maintain.

## Information Architecture

### 1. Header Strip

Show:

- religion icon
- state religion name
- doctrine title
- three headline values: authority, tolerance, unity
- one small alert slot for crisis states such as schism or holy site threatened

Purpose:

- gives the player immediate political context

### 2. Left Column: Faith Estate

Show:

- religion summary card
- clergy leader card
- leader traits
- devout approval
- list of current faith pressures

Faith pressures are short status rows such as:

- minority unrest rising
- pilgrimage tax disputed
- reform council ready

This column should answer: who is in charge and what are they demanding right now.

### 3. Center Column: Doctrine And Reform

Top block:

- three doctrine pillars
- one active pillar highlighted
- short modifier summary below each pillar

Middle block:

- reform progress bar
- current stage label
- three reform actions shown as large buttons

Bottom block:

- event history or last council outcome

This column is the gameplay core.

### 4. Right Column: Holy Sites

Show 3 to 5 holy site cards:

- site icon
- site owner
- controlled by player or not
- bonus granted
- tension state if contested

If you later add map integration, this column can swap into a mini holy map.

### 5. Bottom Action Bar

Recommended major actions:

- convert state religion
- convene council
- appoint new religious leader
- proclaim doctrine
- declare holy claim

These should be gated by scripted triggers and not all visible at once.

## Gameplay Mapping

### Headline Values

Use:

- `religious_authority`
- `religious_tolerance`
- `religious_unity`

All three should be country variables backed by script values for display logic.

### Suggested Buttons To Script

- `religion_open_council_button`
- `religion_replace_leader_button`
- `religion_proclaim_doctrine_button`
- `religion_convert_state_button`
- `religion_assert_holy_site_button`

These should live in a dedicated scripted buttons file instead of being embedded into journal entries.

### Suggested Script Files

- `gui/religion_panel.gui`
- `common/scripted_guis/religion_gui.txt`
- `common/scripted_buttons/tiec_religion_buttons.txt`
- `common/script_values/tiec_religion_values.txt`
- `common/scripted_triggers/tiec_religion_triggers.txt`
- `common/journal_entries/tiec_religion_journal_entries.txt`
- `events/tiec_religion_events.txt`
- `localization/simp_chinese/replace/tiec_religion_panel_l_simp_chinese.yml`

## Implementation Recommendation

### Phase 1

- add country panel entry button
- add religion panel shell
- display state religion, doctrine, authority, tolerance, unity
- show three holy sites

### Phase 2

- connect reform progress bar
- add doctrine buttons
- add leader replacement event chain

### Phase 3

- add gradual conversion actions
- add holy war and holy site claim integration
- add crisis states such as schism and heresy

## Why This Layout Fits Your Mod

Your mod already uses:

- custom `gui`
- `scripted_guis`
- `scripted_button`
- journal-entry reform chains

So the safest design is:

- GUI for presentation
- buttons for player actions
- journal entries and events for staged reform
- variables and modifiers for religion state

That keeps the religion system readable, expandable, and consistent with the rest of the mod.
