BREAKS = [
 ("suffix-none", "src/core/mapping/insertion.ts", "suffix: following.trim() !== \"\" ? lineEnding : \"\",", "suffix: \"\",", ["core/mapping/insertion.test.ts"]),
 ("heading-one-eol", "src/core/mapping/insertion.ts", "firstLineBlank ? lineEnding : lineEnding + lineEnding,", "firstLineBlank ? lineEnding : lineEnding,", ["core/mapping/insertion.test.ts"]),
 ("crlf-lf", "src/core/mapping/insertion.ts", "text.includes(\"\\r\\n\") ? \"\\r\\n\" : text", "text.includes(\"\\r\\n\") ? \"\\n\" : text", ["core/mapping/insertion.test.ts"]),
 ("open-beyond", "src/session/features/blockEdits.ts", ": !planInsertion(document.getText(), message.insertAfterLine))) {", ": false)) {", ["session/blockReq.requirements.test.ts"]),
 ("open-error-blank", "src/page/features/blockSourceEditor.ts", "edit.status.textContent = message.error;", "edit.status.textContent = \"\";", ["page/blockReq.requirements.test.ts"]),
]
