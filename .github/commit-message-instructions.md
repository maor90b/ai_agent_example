# Commit Message Instructions

Generate commit messages following this exact structure:

## Format

```
<title>

<summary>

Detailed changes:

1. <file1>:
   - <change 1>
   - <change 2>
   - <change 3>

2. <file2>:
   - <change 1>
   - <change 2>
```

## Rules

### Title
- A short, imperative-mood sentence (max ~72 characters).
- Describes the overall purpose of the commit (e.g., "Add user authentication middleware").
- Do NOT end with a period.

### Summary
- 1–2 sentences summarizing **what** was done and **why**.
- Separated from the title by a blank line.

### Detailed Changes
- Start with the line: `Detailed changes:`
- List every changed file in **numeric order** (1, 2, 3…).
- For each file, write its relative path followed by a colon.
- Under each file, list every meaningful change as a bullet (`-`).
- Be specific — mention functions, classes, variables, or logic that changed.
- Keep bullets concise but informative.

## Example

```
Add JWT-based authentication to API routes

Implemented JWT token verification middleware and applied it to all
protected API routes. Refactored user controller to return tokens on login.

Detailed changes:

1. src/middleware/auth.ts:
   - Added verifyToken() middleware function
   - Reads token from Authorization header
   - Returns 401 on missing or invalid token

2. src/controllers/userController.ts:
   - Updated login() to generate and return a JWT token
   - Added token expiration set to 24 hours

3. src/routes/api.ts:
   - Applied verifyToken middleware to /profile and /settings routes
   - Removed legacy session-based auth check

4. package.json:
   - Added jsonwebtoken dependency
```
