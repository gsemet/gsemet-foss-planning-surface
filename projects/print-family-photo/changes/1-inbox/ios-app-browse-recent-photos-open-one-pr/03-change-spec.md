# iOS app: Photos-like grid, multi-select, dated print preview, AirPrint

## Goal

The first version of PrintFamilyPhoto, on iPhone. The user browses the whole photo library in a
grid that looks very close to the iOS Photos app, opens a photo full screen or selects several,
and taps Print. A preview shows each photo as it will be printed, with its date in small type
centered at the bottom, on a paper format the user picks. A button then opens the iOS print sheet
(AirPrint) and prints it.

The same pull request lays the project's agentic base: a minimal `AGENTS.md` and a
`constitution.md`, so that later CRs can be carried out by agents.

## Starting point

`origin/main` of [gsemet/PrintFamilyPhoto](https://github.com/gsemet/PrintFamilyPhoto) holds only
`LICENSE`. The local checkout (`C:/Users/gaeta/Projets/PrintFamilyPhoto`) has an uncommitted
SwiftUI scaffold: `AGENTS.md`, `README.md`, `project.yml` (XcodeGen, iOS 17,
`NSPhotoLibraryUsageDescription` already set), `justfile` (`generate`, `lint`, `build`, `test`,
`gate`, destination `platform=iOS Simulator,name=iPhone 15`), `.swiftlint.yml`, `.gitignore`,
`.github/workflows/ci.yml` (lint, then `just test` on `macos-latest`),
`Sources/PrintFamilyPhoto/{PrintFamilyPhotoApp,ContentView,AppInfo}.swift` and
`Tests/PrintFamilyPhotoTests/AppInfoTests.swift`. This specification is written on that scaffold.
How the scaffold reaches the CR's branch is open (question 1).

## What changes

### Project settings (`project.yml`)

- iPhone only: the app target sets `TARGETED_DEVICE_FAMILY: "1"`. iPad is not supported in this CR.
- `NSPhotoLibraryUsageDescription` stays. Its text explains why the app needs the library
  ("Choose family photos to print.", or a clearer sentence in the same spirit).
- Every new source file goes under `Sources/PrintFamilyPhoto/` and every new test under
  `Tests/PrintFamilyPhotoTests/`. XcodeGen picks them up and `*.xcodeproj` is never committed.

### Access to the photo library

- A type (e.g. `Sources/PrintFamilyPhoto/Library/PhotoLibraryAccess.swift`) reads
  `PHPhotoLibrary.authorizationStatus(for: .readWrite)` and calls
  `PHPhotoLibrary.requestAuthorization(for: .readWrite)` while the status is `.notDetermined`.
- **Denied or restricted:** instead of the grid, a screen explains why the app needs access to the
  photos, with a button that opens the app's page in Settings
  (`UIApplication.openSettingsURLString`). Coming back from Settings with access granted shows the
  grid.
- **Limited:** the grid shows only the photos the user authorized, which is what PhotoKit returns
  in that state.
- Keep the PhotoKit calls behind a small protocol so the state handling (status to screen) can be
  covered by a unit test with a fake.

### Grid (replaces `ContentView`)

- `ContentView.swift` gives way to the grid (e.g. `Sources/PrintFamilyPhoto/Grid/PhotoGridView.swift`
  and its model). `PrintFamilyPhotoApp` shows the access flow, then the grid.
- It shows **the whole library** (all image assets, `PHAsset.fetchAssets(with: .image, …)`), sorted
  by date ascending: **newest at the bottom**, as in the iOS Photos app. It opens scrolled to the
  bottom and scrolls continuously (a lazy grid, no pages), with thumbnails loaded on demand through
  `PHCachingImageManager`.
- **Look very close to the iOS Photos app:** square thumbnails cropped to fill, 3 columns in
  portrait with about 1 pt spacing, edge to edge, the system navigation bar and a **Select** button
  at the top right.

### Full-screen photo

- A tap on a thumbnail opens the photo **full screen**, fitted to the screen on a black or system
  background, as in Photos, with a way back to the grid.
- A **Print** action (a printer toolbar button) opens the print preview for this one photo.

### Select mode (multi-selection)

- **Select** turns the grid into a Select mode like Photos: a tap toggles a photo's checkmark
  instead of opening it, the title shows how many photos are selected, and **Cancel** leaves the
  mode and clears the selection.
- A **Print** action (bottom toolbar, enabled once at least one photo is selected) opens the print
  preview for **all the selected photos**.
- Multi-selection supersedes the earlier one-photo-at-a-time idea. The full-screen Print action is
  a selection of one.

### Print preview

- One screen (e.g. `Sources/PrintFamilyPhoto/Print/PrintPreviewView.swift`) shows each photo of the
  selection as it will be printed: the photo on the chosen paper, with its date in small type
  centered at the bottom. With several photos the user moves through the pages; each photo is one
  page.
- **Paper format picker:** the user chooses the format, and the preview redraws to its proportions.
  The formats live in one tested type (e.g. `Sources/PrintFamilyPhoto/Print/PaperFormat.swift`):
  at least **10x15 cm (4x6 in)**, **13x18 cm** and **A4**, each with its name and size in
  points (1 in = 72 pt, 1 cm = 72 / 2.54 pt). The rest of the list is open (question 2).
- The page layout (where the photo and the date go on a page of a given size) is computed by a plain
  Swift type (e.g. `Sources/PrintFamilyPhoto/Print/PrintLayout.swift`) and shared by the preview and
  the printed page, so the preview matches the print.
- A **Print** button opens the iOS print sheet.

### Date on the print

- The date is the photo's **capture date**, with the **creation date** as fallback: the EXIF
  `DateTimeOriginal` of the image when present, else `PHAsset.creationDate`.
- It is formatted for the device's language as a long date with no time (e.g.
  "19 December 2026" in British English), through `Date.FormatStyle(date: .long, time: .omitted)`
  with the current locale. It is printed small and centered at the bottom of the page.
- The choice of date and its formatting live in one tested type (e.g.
  `Sources/PrintFamilyPhoto/Print/PrintDate.swift`), with the locale passed in so tests are
  deterministic.

### Printing (AirPrint)

- The **real print**, in this CR: `UIPrintInteractionController` with
  `UIPrintInfo.outputType = .photo`, one page per selected photo, each drawn by the same
  `PrintLayout` as the preview (a `UIPrintPageRenderer` or rendered page images).
- The chosen format drives the paper: the controller's delegate answers
  `printInteractionController(_:choosePaper:)` with
  `UIPrintPaper.bestPaper(forPageSize:withPapersFrom:)` for the format's size.

### Agentic base: `AGENTS.md` and `constitution.md`

Both files are **as small as possible**. Trust the models with modern conventions and write down
only the small problems that are easy to avoid.

- **`AGENTS.md`**: the rules that always apply, in a few lines. What the project is (native iOS,
  SwiftUI, iPhone, iOS 17+), that building and testing need macOS with Xcode and that a gate not run
  is never reported as passed, the fast gate (`just lint`) and the long gate (`just gate`), and a
  pointer to `constitution.md` for any change. The current scaffold's longer sections move to
  `constitution.md` or go away.
- **`constitution.md`** (repository root): the rules for changing the project.
  - How to build: `brew install xcodegen swiftlint just`, `just generate`, `just gate`.
  - How to add a patch: a branch, a unit test with each behaviour change, `just gate` green, a
    short imperative commit subject.
  - iOS conventions: SwiftUI, small views, logic in plain Swift types that unit tests cover,
    PhotoKit and UIKit printing behind small seams.
  - Easily avoided pitfalls, one line each, for example: never edit or commit `*.xcodeproj` (change
    `project.yml`, then `just generate`); new files need `just generate`; `Info.plist` is generated
    from `project.yml`; the simulator named in the `justfile` must exist in the installed Xcode;
    photo access has three outcomes (full, limited, denied) and each one needs handling.
- `README.md` points to both files.

## Decisions from the grill

- Grid: the whole library, newest at the bottom like Photos, continuous scrolling.
- Open a photo: a tap opens it full screen.
- Paper: a format picker in the print preview (10x15 cm / 4x6 in, 13x18 cm, A4, …); the user
  chooses.
- Date: capture date, with creation date as fallback, small and centered at the bottom, formatted
  for the device's language.
- Printing: real printing in this CR, through the iOS print sheet (AirPrint) opened from the
  preview.
- Look: very close to the iOS Photos app.
- Multi-selection: in scope; a Select mode like Photos, then Print for all the chosen photos.
- Library access: denied gives an explanation screen with a button to Settings; limited shows only
  the authorized photos.
- Devices: iPhone only.
- Proof: unit tests (date, paper formats), then the app in the iOS simulator with screenshots of the
  grid, the full-screen photo and the print preview.
- Agentic base in the same CR: a minimal `AGENTS.md` and a `constitution.md`, both as small as
  possible.
- Where it runs: implementation drivers on the MacBook Pro; planning on the surface.

## Out of scope

- iPad, Mac Catalyst, landscape-specific layouts beyond what SwiftUI gives for free.
- Editing photos (crop, rotate, filters), albums, search, Memories, or any other Photos tab.
- Choosing a different date, editing its text, its font or its position.
- Several photos on one page, borders and layout options beyond the paper format.
- Managing the limited selection from inside the app.
- App Store distribution, signing, TestFlight.

## Evidence

All on the MacBook Pro (macOS with Xcode), at the head under test.

1. `just gate` green: `swiftlint --strict`, then build and unit tests on the iOS simulator. Paste
   the test summary.
2. Unit tests, at least:
   - **Date:** EXIF capture date preferred over the creation date; creation date used when there
     is no capture date; long date with no time for a fixed locale (e.g. `en_GB` gives
     "19 December 2026", `fr_FR` gives "19 décembre 2026").
   - **Paper formats:** each required format (10x15 cm / 4x6 in, 13x18 cm, A4) exists with its
     size in points, within a rounding tolerance.
   - **Layout:** for each format the photo and the date stay inside the page, and the date sits
     centered at the bottom.
   - **Access:** each authorization status maps to its screen (request, grid, limited grid,
     explanation).
3. The app run in the iOS simulator, with photos added to it (`xcrun simctl addmedia`), and
   screenshots (`xcrun simctl io booted screenshot`) saved in the CR's `evidence/`:
   - the grid (newest at the bottom, Photos-like look);
   - the full-screen photo;
   - the print preview with the date at the bottom and the format picker visible.
   No screenshot may show the username or the home folder.
4. `project.yml` builds an iPhone-only target (`TARGETED_DEVICE_FAMILY` = `1` in the generated
   build settings, `xcodebuild -showBuildSettings`).
5. `AGENTS.md` and `constitution.md` read at the head under test: both present, short, and
   `AGENTS.md` points to `constitution.md`.
6. CI: the pull request's run of `.github/workflows/ci.yml` is green. The local run cannot prove
   that the `macos-latest` runner has the simulator named in the `justfile` (`iPhone 15`) or that
   Homebrew installs `xcodegen`, `swiftlint` and `just` there. Only the first CI run proves that.

## Questions for the Chief of Staff

1. **The scaffold is not on `origin/main`.** Only `LICENSE` is there, and the scaffold this
   specification builds on is untracked in the local checkout, so a CR worktree cut from
   `origin/main` will not have it. Should the scaffold be committed to `main` before the batch, or
   should this CR's pull request carry it (CI workflow included)?
2. **Paper formats beyond the three named:** the answers say "10x15, 13x18, A4, …". Should others
   join the list (e.g. US Letter, 5x7 in, 9x13 cm), or are the three enough for this CR?
3. **Photo on the page:** should it be fitted whole inside the margins (white borders, nothing cut)
   or fill the page and get cropped? Should the page turn to landscape for a landscape photo?
4. **A photo with neither a capture nor a creation date:** print it without a date, or something
   else?
5. **CI simulator:** if the `macos-latest` image no longer ships an `iPhone 15` simulator, may the
   coder change the `justfile` destination to one the runner has?
