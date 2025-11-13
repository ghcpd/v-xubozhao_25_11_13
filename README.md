# Accessible UI — Example

This repository contains a small static HTML example that demonstrates a set of UI/UX and accessibility improvements applied to an originally broken page.

## Project Overview

- Main page: `index.html`
- Styling: `styles.css` (extracted from the original inline styles)

The goal was to improve readability, accessibility, responsive layout, and UI interactions while keeping the page minimal and framework-free.

## What I changed

- Semantic HTML: used `header`, `main`, `footer`, and landmarks where appropriate.
- Accessibility:
  - Properly associated `label` elements with `input` via `for` + `id`.
  - `aria-live`, `role="status"`, `aria-atomic` for live status announcements.
  - `aria-invalid` toggled dynamically on invalid form fields.
  - Added `skip to content` link and `:focus-visible` styles for keyboard users.
  - Added `role="img"` + `aria-label` on logo and `role="navigation"` on nav element.
  - Keyboard and focus management: focus state, resetting validation state, focusing status message for screen-readers.

- Readability & Visual
  - Higher contrast, improved font-size, spacing, and layout.
  - Hover/active/focus states for interactive elements.
  - Responsive layout with CSS Grid: 2-column form on wide screens, single-column on mobile.

- Interactivity:
  - Client-side form validation for name (required) and email (optional but format-checked).
  - Accessible status area for error and success messages.

- Code organization:
  - Extracted CSS into `styles.css` and kept minimal inline tweaks in `index.html`.

## How to run locally

Open PowerShell and run the following commands from the project root:

```powershell
cd 'e:\Bug Bash\11_13\S435'
Start-Process -NoNewWindow -FilePath python -ArgumentList '-m','http.server','3000' -WorkingDirectory 'e:\Bug Bash\11_13\S435'
# Open http://localhost:3000 in your browser
```

You can also run a quick check in PowerShell to validate the page loads:

```powershell
(Invoke-WebRequest 'http://localhost:3000').StatusCode
```

Successful output should be `200`.

## Manual testing checklist

- Keyboard navigation
  - Tab through the page. The "Skip to content" link appears and the heading and controls are focusable.
  - The visible focus outline appears for inputs and buttons.

- Form validation
  - Submit with empty name: error message announced by screen reader; `aria-invalid` set on the name input.
  - Submit with invalid email: error message announced and `aria-invalid` set.
  - Submit with valid data: success message displayed and announced.
  - Reset the form clears errors and hides status messages.

- Responsiveness
  - On narrow viewports, form stacks into a single column.
  - Buttons and input sizes remain usable on mobile widths.

- Visual checks
  - Adequate contrast between text and background.
  - Buttons display hover/focus states and interactions are smooth.

## Suggested automated checks

- Lighthouse (Chrome):
  - `npx lighthouse http://localhost:3000 --output html --output-path=report.html --silent --chrome-flags='--headless'`

- Axe CLI (requires `npm i -g @axe-core/cli`):
  - `axe http://localhost:3000`

- Pa11y:
  - `npx pa11y http://localhost:3000`

## Future improvements

- Add unit/acceptance tests for input validation and keyboard navigation (Playwright or Cypress).
- Integrate an automated accessibility check into CI (aXe or Pa11y in GitHub Actions).
- If the app will accept real submissions, add server-side validation and sanitization.
- Expand form with ARIA hints and possible inline error messages per input for improved UX.

## Contributors
- GitHub Copilot (edits made via automated assistance and file modifications)

## License
This example is provided as-is for demonstration and testing purposes.

