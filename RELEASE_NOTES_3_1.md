# Release notes for 3.1

Revision maintainer Ayush Maurya

## Changes

- Read audio targets, caption limits, safe zones and scene thresholds from the
  packaged configuration in the main quality workflow.
- Check story notes and require a style lock for new plans through the CLI.
- Require a completed independent review for archiving, with evidence for each
  gate and scores for each editorial pillar.
- Record accepted review results in the wins log.
- Clarify role ownership and shorten role filenames.
- Add revision attribution and preserve the original license and font notices.

## Limits

The reviewer is supplied by the user or a separate context. The software checks
the response fields and evidence presence. It cannot establish reviewer
independence or judge creative quality on its own.

The existing render engines cover mythology and horror. A full render and
automated tests have not been run for this revision. The legacy test files are
unchanged and use a mixture of unittest and pytest conventions. Use pytest to
discover both styles when you choose to run the suite.

The original license restricts resale and claims of original authorship.
This revision credits Ayush Maurya for modifications.

The default watermark now reads Ayush Maurya. Style change requests can be recorded with scripts/style_request.py.
