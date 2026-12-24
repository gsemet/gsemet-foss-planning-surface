import io, sys

def edit(path, old, new, count=1):
    text = io.open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in text
    if crlf:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    found = text.count(old)
    if found != count:
        sys.exit(f"{path}: expected {count} of {old!r}, found {found}")
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))

p = "src/page/features/checkboxes.ts"
edit(p, """  /** The scroll anchor fields every edit message carries. */
  anchorField(): Record<string, unknown>;
}
""", """  /** The scroll anchor fields every edit message carries. */
  anchorField(): Record<string, unknown>;
  /** Runs a scroll the page makes on purpose, which the next settling pass keeps. */
  ownScroll(run: () => void): void;
}
""")
edit(p, """  // @implements_req SwRS-MDOKFSTUDIO-MDEXT-006
  /** The keys of a focused radio option""", """  // @implements_req SwRS-MDOKFSTUDIO-MDEXT-006
  // @implements_req SwRS-MDOKFSTUDIO-WORK-020
  /** The keys of a focused radio option""")
edit(p, """    (next as HTMLElement).focus?.();
""", """    // The browser scrolls to an option out of the window: the page keeps that scroll.
    deps.ownScroll(() => (next as HTMLElement).focus?.());
""")

p = "src/page/features/frontmatterListEditor.ts"
edit(p, """// @implements_req SwRS-MDOKFSTUDIO-FM-026
/** Builds the list editor""", """// @implements_req SwRS-MDOKFSTUDIO-FM-026
// @implements_req SwRS-MDOKFSTUDIO-WORK-020
/** Builds the list editor""")
edit(p, """    itemRow?.querySelector?.<HTMLInputElement>("[data-okf-list-item-input]");
""", """    itemRow?.querySelector?.<HTMLInputElement>("[data-okf-list-item-input]");
  // The browser scrolls to an item out of the window: the page keeps that scroll.
  const focusKeepingScroll = (element: HTMLElement | null | undefined): void =>
    rt.scroll.ownScroll(() => element?.focus?.());
""")
edit(p, "    itemInput(itemRow)?.focus?.();\n", "    focusKeepingScroll(itemInput(itemRow));\n")
edit(p, "    itemInput(movedRow)?.focus?.();\n", "    focusKeepingScroll(itemInput(movedRow));\n")
edit(p, "    target.focus?.();\n", "    focusKeepingScroll(target);\n")
edit(p, "      input.focus?.();\n", "      focusKeepingScroll(input);\n")
edit(p, "      focusTarget?.focus?.();\n", "      focusKeepingScroll(focusTarget);\n")
edit(p, "        itemInput(newRow)?.focus?.();\n", "        focusKeepingScroll(itemInput(newRow));\n")
edit(p, "    itemInput(rows[rows.length - 1])?.focus?.();\n", "    focusKeepingScroll(itemInput(rows[rows.length - 1]));\n")
edit(p, "      (firstInput || addButton)?.focus?.();\n", "      focusKeepingScroll(firstInput || addButton);\n")

p = "src/page/modules/tabs.ts"
edit(p, """// @implements_req SwRS-MDOKFSTUDIO-MYST-023
/** `onChange` runs after any change of a tab shown by a set: a click, a key, a sync follow, `reveal`. */
export function installTabs(document: TabsDocument, onChange?: () => void): TabsControl {
""", """// @implements_req SwRS-MDOKFSTUDIO-MYST-023
/**
 * `onChange` runs after any change of a tab shown by a set: a click, a key, a sync follow, `reveal`.
 * `ownScroll` runs a scroll the page makes on purpose: the one to a tab a key focuses.
 */
export function installTabs(
  document: TabsDocument,
  onChange?: () => void,
  ownScroll: (run: () => void) => void = (run) => run(),
): TabsControl {
""")
edit(p, """  // @implements_req SwRS-MDOKFSTUDIO-MYST-023
  // Selects `tab` and records""", """  // @implements_req SwRS-MDOKFSTUDIO-MYST-023
  // @implements_req SwRS-MDOKFSTUDIO-WORK-020
  // Selects `tab` and records""")
edit(p, "    if (focus) tab.focus();\n", "    if (focus) ownScroll(() => tab.focus());\n")

p = "src/page/modules/codeCopy.ts"
edit(p, """  post: (text: string, done: (result: { ok?: boolean; reason?: string }) => void, userGesture: boolean) => void,
): { hide(): void; refresh(change?: ContentChange): void } {
""", """  post: (text: string, done: (result: { ok?: boolean; reason?: string }) => void, userGesture: boolean) => void,
  /** Runs a scroll the page makes on purpose: the one to the block Shift+Tab goes back to. */
  ownScroll: (run: () => void) => void = (run) => run(),
): { hide(): void; refresh(change?: ContentChange): void } {
""")
edit(p, """  // Keyboard path: focusing a block reveals the button, Tab goes on to it, Shift+Tab comes back.
""", """  // Keyboard path: focusing a block reveals the button, Tab goes on to it, Shift+Tab comes back.
  // @implements_req SwRS-MDOKFSTUDIO-WORK-020
""")
edit(p, "      (current as HTMLElement).focus();\n", "      ownScroll(() => (current as HTMLElement).focus());\n")

p = "src/page/modules/inlineThread.ts"
edit(p, """    done: (result: { ok?: boolean; reason?: string }) => void,
  ): void;
}
""", """    done: (result: { ok?: boolean; reason?: string }) => void,
  ): void;
  /** Runs a scroll the page makes on purpose: the one to the reply field. */
  ownScroll?(run: () => void): void;
}
""")
edit(p, """  // @implements_req SwRS-MDOKFSTUDIO-REVIEW-030
  const build""", """  const ownScroll = (run: () => void): void => (deps.ownScroll ? deps.ownScroll(run) : run());

  // @implements_req SwRS-MDOKFSTUDIO-REVIEW-030
  // @implements_req SwRS-MDOKFSTUDIO-WORK-020
  const build""")
edit(p, "        field.focus();\n        return;\n", "        ownScroll(() => field.focus());\n        return;\n")

p = "src/page/runtime.ts"
edit(p, """  const codeCopy = installCodeCopy(document, window, (text, done, userGesture) =>
    hostRequests.ask("previewCopyText", { text, userGesture }, {}, done));
""", """  const codeCopy = installCodeCopy(document, window, (text, done, userGesture) =>
    hostRequests.ask("previewCopyText", { text, userGesture }, {}, done), (run) => rt.scroll.ownScroll(run));
""")
edit(p, """  const tabs = installTabs(document, () => rt.scroll.stabilizeLayout());
""", """  const tabs = installTabs(document, () => rt.scroll.stabilizeLayout(), (run) => rt.scroll.ownScroll(run));
""")
edit(p, """    anchorField: () => rt.scroll.anchorField(),
  });
  // Inline threads""", """    anchorField: () => rt.scroll.anchorField(),
    ownScroll: (run) => rt.scroll.ownScroll(run),
  });
  // Inline threads""")
edit(p, """    ask: (type, payload, done) => hostRequests.ask(type, payload, {}, done),
  });

  // The features (no listener""", """    ask: (type, payload, done) => hostRequests.ask(type, payload, {}, done),
    ownScroll: (run) => rt.scroll.ownScroll(run),
  });

  // The features (no listener""")

p = "src/page/modules/findBar.ts"
edit(p, """        (target as HTMLElement).focus();
      } else {
        // The hidden field""", """        // The reader closes the bar at the match: the page does not scroll to what takes the focus back.
        (target as HTMLElement).focus({ preventScroll: true });
      } else {
        // The hidden field""")

p = "src/page/features/hostDialogs.ts"
edit(p, """    (open.previous as HTMLElement | null)?.focus?.();
""", """    // The page stays where the reader left it, even with that element out of the window.
    (open.previous as HTMLElement | null)?.focus?.({ preventScroll: true });
""")
print("ok")
