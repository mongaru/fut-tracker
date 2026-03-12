# fut-tracker
Web application to visualize results of the Premier League Football games

## Change Log

### 2026-03-12
- Added session protection to user and file routes.
- Converted login page to standalone template with proper Bootstrap styling and viewport meta.
- Applied Bootstrap dashboard header layout across users/files/results pages with appropriate toolbar buttons.
- Fixed CSS: removed custom sidebar and body padding; leveraged Bootstrap grid for layout.
- Updated logout functionality and added menu with sign-out link, icons, and separator.
- Sanitized CSV headers during ingestion to match model fields (spaces to underscores).
- Improved base template with CDN links for Bootstrap icons; integrated dashboard example layout.
- Added blue action buttons on pages for add user/upload CSV.
- Prepared initial commit and documented modifications.
- Updated `requirements.txt` with additional dependencies (bcrypt, itsdangerous, numpy, pydantic[email]) and version bumps.
- Refactored templates and controllers for login-page isolation and protected routes; added consistent dashboard header, toolbar buttons, and Bootstrap icons across pages.
- Adjusted CSS and base layout to mirror Bootstrap dashboard example; removed custom sidebar rules.
- Sanitized CSV column names during ingestion.
- Added logout route and improved session handling.

