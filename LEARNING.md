# Conversation evidence

AI-drafted task summary, not a transcript or grade. It may be public. Use actual
short words or labeled paraphrases; disclose help and leave missing responses
pending. The learner reviews, corrects or removes new excerpts before commit/push.
Accuracy approval is not proof of understanding. Label simulated trials explicitly.

**Available conversation context:** This chat began at the neutral APP-001 foundation. Earlier conversation context is unavailable.

## APP-001

- Prediction: The step-by-step style will make getting started less confusing and easier.
- Check interpretation: The check would catch a site that does not show the app name, logo, headline, or promise correctly. It would not catch visual quality, confusion, or placement problems.
- Browser observation: “a hero on the main page with a description of the page.” After the update, the “See the next step” button helps because it shows what comes next without having to look too hard.
- Keep decision: Keep the revised IdeaPath homepage and its “Start Planning Your App” button.
- Review: Learner confirmed the new APP-001 excerpts and final keep decision were accurate to keep.
- Help/gaps: AI drafted the calm practical Guide visual direction after the learner chose IdeaPath, its visitor, promise, and archetype. Developer Mode was enabled to allow the Windows symlink-safety test to run.
- Evidence links / next step: [APP-001 issue #1](https://github.com/jyb4/app-studio/issues/1) closed when [PR #2](https://github.com/jyb4/app-studio/pull/2) merged; full APP-001 checks passed, including actual Chromium, and 2 latest CI checks passed. Next: agree APP-002 scope.

## APP-002

- Prediction: Before login, `GET /api/me` should show no signed-in user or return an unauthorized error. After login, it should return safe information about the signed-in user.
- Check interpretation: The unauthenticated `GET /api/me` check would catch someone accessing the endpoint without logging in. It would not catch post-login problems such as wrong, missing, or cross-account user data.
- Browser observation: After logging out and revisiting the private dashboard, the browser showed the Log in page.
- Keep decision: Keep because users are sent to login after logout and cannot access the private dashboard; this protects private information and clearly tells them to log in again.
- Review: Learner confirmed the new APP-002 excerpts were accurate to keep.
- Help/gaps: AI clarified that this app exposes a username rather than email, kept the dashboard to a simple signed-in welcome, and created a throwaway local test account at the learner's request.
- Evidence links / next step: [APP-002 issue #3](https://github.com/jyb4/app-studio/issues/3); full APP-002 checks passed, including actual Chromium. Next: commit and open PR.

## APP-003

- Prediction: Pending.
- Check interpretation: Pending.
- Browser observation: Pending.
- Keep decision: Pending.
- Review: Pending.
- Help/gaps: Pending.
- Evidence links / next step: Keep APP-002 before agreeing this lesson.
