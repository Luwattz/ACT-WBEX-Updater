# Changelog

## v1.2.6 — 2026-12-29

- Support long Windows paths when reading WBEX files, staging resources,
  updating preferences, backing up installations and rolling back changes.
  Reports continue to show ordinary drive and network paths.

## v1.2.5 — 2026-12-29

- Match all WBEX updates by GUID, including extensions whose name and shortid
  have changed. Use the incoming package metadata for default loading.

## v1.2.4 — 2026-12-27

- Size the main window to fit the actual Windows font and display scale.
- Keep the save and close actions visible when the technical details or
  license window is small. Long text scrolls independently.
- Improve the contrast of control borders, keyboard focus and selected text
  in both light and dark themes.

## v1.2.3 — 2026-12-14

- Combine file selection and drag-and-drop in a compact window. Show the
  selected WBEX filename and Ansys version above their editable paths.
- Clarify check and update actions, localize the theme switch and simplify
  dialogs while retaining process warnings and recovery information.
- Add a save-log button to the technical details window.

## v1.2.2 — 2026-11-03

- Apply the current theme background when opening the license viewer, removing
  the light border around its content in dark mode.

## v1.2.1 — 2026-11-03

- Include original third-party licenses, copyrights and source provenance in
  both standalone layouts and Python packages; retain the application's MIT license.
- Add an offline license viewer with save support and --export-licenses for
  standalone executables, including single-file distributions.
- Pin the audited Windows build to Python 3.13.15 / PyInstaller 6.16.0 and publish
  only after tests, executable metadata checks and both layouts' self-checks pass.

## v1.2.0 — 2026-11-02

- Highlight the drop-zone border while a single WBEX file is dragged over it;
  clear the highlight on leave, cancellation, drop or when an update starts.

## v1.1.0 — 2026-10-27

- License the project under the MIT License.
- Ask before forcibly closing running Ansys hosts, then revalidate and continue
  the GUI update after they exit; declining cancels without changing the installation.
- Replace the upload drop-zone arrow with a plus icon.
- Include the MIT license in both standalone distributions.

## v1.0.0 — 2026-10-25

- First independent release of ACT WBEX Updater by Intelligent Efficiency Team.
- Install/replace user ACT extensions offline, back up the previous installation,
  verify installed resources and set Load as default without launching Workbench.
- Prefer a valid v241 installation; otherwise select the newest installed version.
- Support WBEX drag and drop, check-only mode, rollback and clear result dialogs.
- Default Dark mode, compact sliding Dark/Light switch and gradual theme changes.
- Synchronize Windows 11 caption colors with the client-area fade.
- Include native DPI-aware, multi-resolution application/taskbar icons.
- Offer a fast-start folder ZIP and an optional self-contained single EXE.
