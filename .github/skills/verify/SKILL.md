---
name: verify
description: Verify the code and the generated document
---
1. Add any missing verification tests per [testing](../../../reference_docs/standards/testing.md), then run the complete `test_command` from `project_settings.json`, including unit and integration tests. This is the comprehensive test run; implementation-stage targeted runs do not replace it.
2. Generate the output document. Check required sections, accuracy against the source, `Not Found` handling, no secrets, working links.
3. Write `<artifacts>/verification.md` using [template](template.md).
