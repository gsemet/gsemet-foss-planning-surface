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
The scaffold is committed to `main` before the batch.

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
  points (1 in = 72 pt, 1 cm = 72 / 2.54 pt). Exactly these three.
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

## Decisions after the spec's questions

- The scaffold is committed to `main` before the batch (by the user), so the CR branch starts from it and does not add it.
- Paper formats: exactly 10x15 cm (4x6 in), 13x18 cm and A4.
- Photo on the page: fitted whole inside white margins, never cropped; the page is always portrait, so a landscape photo is fitted on it.
- A photo with neither a capture nor a creation date prints with no date line.
- If the `macos-latest` runner has no `iPhone 15` simulator, the coder may change the `justfile` destination to one it has.
## Amendment of 2026-12-19 (the user's word, batch 01, after round 2)

The user asked to finish this CR with these additions, all in this CR and this pull request.

1. **Share extension "Print Family Photo".** A new iOS 17 app extension target (`PrintFamilyPhotoShare` in
   `project.yml`, embedded in the app, bundle id `com.example.PrintFamilyPhoto.Share`) that accepts images from the
   share sheet of the Photos app (one or several).
   - It opens on the same print preview as the app: one page per photo, the date at the bottom, the paper
     format picker, and swiping left or right moves from one photo to the next.
   - The print preview code (layout, paper formats, date) is shared by the app and the extension: one set of
     source files compiled in both targets, with no duplicate.
   - The date of a shared photo is read from its image data (EXIF capture date), else the file's creation date,
     else the page has no date line (same rules as in the app).
   - The Print button works as in the app (AirPrint sheet). No photo-library permission is needed in the extension.
   - Unit tests cover what is plain Swift (loading the shared items, the date rules on shared files).
2. **Demo evidence from CI**, by a UI test and `scripts/screenshots.sh` (already on `origin/ci/installable-build`, to be
   brought into this branch): screenshots of the grid, the full-screen photo, the selection and the print
   preview, and two short screen recordings (`xcrun simctl io booted recordVideo`) of the two use cases:
   (a) open the app, select a photo, tap Print, see the preview with the date at the bottom (the demo stops before
   the AirPrint sheet); (b) in the Photos app select a photo, tap Share (bottom left), select another photo,
   choose Print Family Photo in the share sheet, see the preview of the two photos and swipe between them.
   The sample photos are in `Tests/Fixtures/SamplePhotos/` (CC0, credits in `CREDITS.md`).
3. **Installable build artifacts** from CI (`.github/workflows/build-app.yml`, already on that branch): the simulator
   app as a zip and an unsigned `.ipa`.

Not required: signing, App Store, TestFlight. If the Photos share sheet cannot be driven reliably in the CI
simulator, say so in the pull request and record use case (b) as far as it goes; do not fake it.

## Second amendment of 2026-12-20 (the user's word, round 4 granted: `order rounds CR-101 4`, O-2)

Round 4 does these, and only these:

1. **Downsample in the share extension.** `SharedPhotoLoader` must not decode shared images at full resolution: use ImageIO
   thumbnail decoding (`CGImageSourceCreateThumbnailAtIndex` with a maximum pixel size of 2400, the same as the app), so
   that a share of many large photos stays below the extension's memory limit. Add a unit test (an image larger than the
   limit comes out at the limit, the orientation is kept) and a direct test of `PrintPage.make`.
2. **App icon.** Add an `AppIcon` asset (the single 1024 x 1024 universal icon of Xcode 15+, in `Assets.xcassets`,
   referenced from `project.yml`) for the app; the share extension uses the same icon. Design: classic and evocative of
   printing photos, flat and simple, readable at small sizes: for example a white instant-print photo frame with a small
   mountain-and-sun picture, and a dark-blue to teal background gradient, no text, no person, no real photo, no private
   data. Generate the PNG from a script kept in the repo (`scripts/make-app-icon.swift` or Python with Pillow), so the icon is
   reproducible; the PNG is committed.
3. **CI screenshots and demo videos.** Bring in the fixes already on `origin/ci/screenshots-fix` (fast-forward only), then
   run `scripts/screenshots.sh` on the Mac and make sure the two demo clips are complete and cut: the "What's New in
   Photos" screen is handled, dead time before and after is cut out by the marker files, the files are small.
4. After the push, dispatch the "Build app" workflow on the CR branch and report the artifacts.

Not in this round: signing, App Store, TestFlight, other features.

## Third amendment of 2026-12-20 (the user's word, round 5 granted: `order rounds CR-101 5`, O-3)

The user wants pull request #1 to show both use cases well, with the best screenshots and videos. Round 5 changes the UI tests and
the scripts only (no product code), from the findings of an Opus advisor:

1. **Our fixtures, not Apple's.** The demo tests must tap our sample photos (the grid cells counted from the end of the grid, or
   found by their date label), never cells 0 and 1, which are Apple's 2009 sample photos. Give the sample photos an EXIF capture
   date (a script step with `exiftool` or ImageIO, dates spread over several years) so the dated preview shows a date that is
   not the run day, and keep the CC0 credits file.
2. **Richer use case 1.** One photo selected, then a second; change the paper format (10x15, 13x18, A4); swipe between the
   pages; the date at the bottom visible; stop before the AirPrint sheet. Wait for the selection animation to end before
   each screenshot, and make the selection checkmarks visible.
3. **Use case 2.** Screenshot the Photos selection with its checkmarks, the share sheet showing Print Family Photo, the
   extension's preview of the two photos and the swipe to the second one.
4. **Stable status bar:** `xcrun simctl status_bar <udid> override --time 9:41 --batteryState charged --batteryLevel 100
   --wifiBars 3 --cellularBars 4` in `scripts/simulator-fixture.sh`.
5. **Publishing.** `.github/workflows/screenshots.yml` publishes the PNGs and, for each demo clip, an animated GIF (inline in
   the pull request comment, small: 360 px wide, about 10 frames per second) next to the MP4 as a download link. The comment
   says that a video can be played in the pull request only by dragging the MP4 into the description in the web editor.
6. **Privacy.** No `ls -l`, hierarchy dump, xcresult or log is published or pasted: only the PNG, GIF and MP4 files made by the
   tests; check the PNGs and the first and last frames of each clip for the username, the home folder and notifications.

## Fourth amendment of 2026-12-20 (round 6, `order rounds CR-101 --note 6`, O-4)

Authorised by the user. Tests and scripts only, no product code.

1. **Notification dialog in clip b.** The first frame of `demo-b-share-from-photos` (MP4 and first GIF frame) shows the iOS
   dialog "Photos Would Like to Send You Notifications". Start the recording of clip b only after that dialog is dismissed
   (for example move the `b.start` mark in `DemoTests.swift` after the dialog handling, or dismiss the dialog in the fixture
   before the recording). The first and last frames of both clips must show no system dialog.
2. **Log hygiene.** Do not print `app.debugDescription` to the test log (`ScreenshotTests.swift`, line 18): the repository
   is public and the job logs are public.
3. **Checks.** `just lint`, `just test`, then `scripts/screenshots.sh` on the Mac. Look at the first, middle and last frames
   of both clips and at all PNGs before committing. Plain `git push` of the CR branch, no force; then the CI results and the
   PR body kept up to date (the PR stays draft).

## Fifth amendment of 2026-12-20 (round 7, `order rounds CR-101 --note 7`, O-5): integration of the user's manual changes

Authorised by the user, who built and validated these changes by hand in a debug session (iOS simulator and a real iPhone). The
Coder of this round does NOT write the feature: it INTEGRATES six existing commits.

1. **Source.** The local-only branch `debug/manual-tweaks` of the same repository (its base is exactly `92fa33d`; the
   commits are visible from the Driver's worktree, no fetch from a remote needed). Cherry-pick, in this order, with `git cherry-pick -x`:
   `9614205`, `9212489`, `d196921`, `3134d8a`, `2473e41`, `62d97f0`. Do not rewrite, squash or drop their intent; fix only
   what a gate or a review requires. Never discard the working tree of the debug session's checkout.
2. **What they bring.** (a) Full-bleed rotated pages shared by the preview and AirPrint, date stamp options (position, styles,
   long/short/ISO format, optional time) with the system locale ("31 octobre 2023" in France) and a thin white outline following the
   letter shapes; (b) a fix of the AirPrint presentation from the share extension (an iOS crash on `UIScreen` focus fallback);
   (c) a Collections tab and a `UICollectionView` grid; (d) localization of the app and the share extension in ten languages;
   (e) a new app icon; (f) captioned demo videos, screenshots, a storyboard and a README under `docs/demo/` and `README.md`.
3. **Tests to add** (missing today): `AirPrintPresenter.printInteractionControllerParentViewController(_:)` returns the parent;
   the `.lproj` bundles of both targets contain `en`, `fr` and the eight other languages; a `fr_FR` date test ("31 octobre
   2023") if not already covered. Keep `PrintLayoutTests`, `PaperFormatTests`, `PrintDateTests`, `DateStampSettingsTests`,
   `PhotoCollectionsTests` green.
4. **Gates.** `just lint`, `just test`, and the long gate `just longgate` on the Mac (the long gate really run, its output
   reported). `scripts/screenshots.sh` must pass with the new `app.collectionViews.cells` and the Photos | Collections tab bar,
   then the CI Screenshots job must be green on the runner (check the first frames of both clips again).
5. **Scope note for the Inspector.** The Collections tab, the `UICollectionView` grid, the ten languages and the new icon go
   beyond the original CR text: the user asked for them explicitly. Review them for correctness and privacy, do not remove them.
6. **Privacy, public repository.** Before the push, review everything new and binary: the two MP4 and six PNG under `docs/demo/`,
   `README.md`, the icon, the `Localizable.strings` files: no username, home folder, machine name, email, team id, signing
   identity, notification or personal photo. Check `git diff` for any signing setting or personal bundle id (none must be
   committed). The read-only Opus advisor reviews the pushed head and the media, as for round 5.
7. **Publishing.** Plain `git push` of the CR branch (no force), CI results, then the PR body updated with the new screenshots and
   clips and the list of what changed (the PR stays draft). Do not touch `main`.
