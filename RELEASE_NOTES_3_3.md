# Release 3.3

Maintained by Ayush Maurya.

- Added separate series bibles and episode numbering.
- Added series and standalone history filters.
- Standalone plans reject series badges. All renderers use the same rule.
- Watermarks are now opt-in. Maintainer attribution remains in the package.
- Global history remains available for originality checks.

The bundled global bible was an empty starter template and now lives under
`memory/series/series_bible.template.json`. Copy any personal continuity
records from older installations into the appropriate series folder after
reviewing their contents.

The changes are packaged without running the test suite or rendering a video.
