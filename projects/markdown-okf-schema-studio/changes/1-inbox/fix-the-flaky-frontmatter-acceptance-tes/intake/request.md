# Fix the flaky frontmatter acceptance test

# Fix the timing race of the frontmatter acceptance test (fm-001-s2)

To be fixed after 1.19.0. Found by the CR-753 Driver in a heavy CI run: the acceptance test of the `frontmatter-schema` group (fm-001-s2, properties table refresh) depends on timing. The code it exercises is not touched by CR-753. Diagnosis: `work/debugger/diagnosis.md` in the CR-753 folder.
