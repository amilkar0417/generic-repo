---
name: document-specs-from-scratch
description: "Create a complete specification package for any repository change. Use only when the user explicitly invokes this skill for documentation before implementation."
---

# Usage

This skill generates a complete specification package for a requested repository change of any type, including a feature, bug, fix, or other change. It includes requirements, a testing plan, a technical design, a test implementation plan, and a development implementation plan.

Use this skill only after the user explicitly invokes it to start documentation
for a planned repository change. It applies to any change type, including a
feature, bug, fix, maintenance task, or another repository change. Do not infer
that the user wants documentation from branch creation, coding start, or other
development activity. For a change that is already implemented, wait for the
user to invoke `document-finished-ticket` instead.

For every document created from a shared template, replace the
`{{documentation_timing}}` placeholder directly below its title with this note:

`Pre-implementation. Written before implementation; records intended behavior and plans, not a retrospective of delivered work.`

Remove the template's guidance comments from the completed document.

# Steps
## Requirements.
1. Ask the user to describe the repository change they want documented. Gather as much detail as possible about its purpose, expected behavior, and specific requirements or constraints.
2. Based on the user's answer, decide whether you need to ask more questions or whether you have enough information to proceed. Keep in mind that "enough information" depends on our expectations for the final requirements file, which can be found in the file ../../templates/change-documentation/01-Requirements.md.
3. If you determine that information is still missing:
   - Explain to the user what information is missing.
   - Ask the user if he wants to answer those questions to improve the requirements or if the prefers to move on with the exisiting info.
   - If the user wants to answer the questions, ask them and gather the answers. You may ask several questions and follow up questions in order to get the necessary information.
   - While asking the questions, keep in mind the expected final format, which can be found in the file ../../templates/change-documentation/01-Requirements.md
4. If you determine that you have enough information to create a clear and unambiguous set of requirements, tell the user that no further clarification is needed and continue with the requirements file.
5. Use the user's destination or reuse existing change documentation. Follow
local conventions for folders, filenames, templates and identifiers. Otherwise
use `docs/changes/<safe-change-id>/` with a unique ticket ID or short slug
and the default filenames below. Resolve bundled paths from this skill's
directory. If templates are missing, write equivalent sections directly.

6. Using the information gathered from the user, create the file `00-Business_Discussions.md`.
7. To create the business discussion, use the guidance provided in `../../templates/change-documentation/00-Business_Discussions.md`.
8. Using the information gathered from the user, create the file `01-Requirements.md`.
9. To create the requirements, use the guidance provided in `../../templates/change-documentation/01-Requirements.md`.

## Testing Plan
1. After creating the requirements file, create a testing plan for the change. The testing plan should include test cases, expected results, and any necessary setup or configuration steps.
2. Create the file `02-Testing_plan.md` in the same folder as the requirements file.
3. To create the testing plan, use the guidance provided in `../../templates/change-documentation/02-Testing_plan.md`.
4. If while creating this file, you realize that you are missing important information from the user, ask the user for that information and update the requirements file accordingly. Make sure to inform the user about any changes made to the requirements file.
5. Use existing scenario IDs or assign stable IDs such as `TST-001`.
   For automated scenarios in scope, draft tests before implementation using
   the project's framework, language and test locations. Link scenarios to
   test paths and titles. If automation is unavailable or outside scope,
   document manual steps, expected results and gaps.

## Technical Design
1. After creating the testing plan, create a technical design for the change. The technical design should include architecture diagrams, data flow diagrams, and any other relevant technical details.
2. Create the file `03-Technical_Design.md` in the same folder as the requirements and testing plan files.
3. To create the technical design, use the guidance provided in `../../templates/change-documentation/03-Technical_Design.md`.
4. If while creating this file, you realize that you are missing important information from the user, ask the user for that information and update the requirements file accordingly. Make sure to inform the user about any changes made to the requirements file.
5. Review tests and procedures against the design. Align setup, assertions and interfaces with the accepted behavior and preserve scenario links.

## Test Implementation Plan
1. After creating the technical design, create a test implementation plan. The plan should explain how the scenarios in the testing plan will be implemented as automated or manual tests.
2. The test implementation plan should define test fixtures, factories, mocks, emulators, test databases, failure injection, test file locations, test commands, CI integration, and traceability from test scenarios to implementation tasks.
3. Create the file `04-Test_Implementation_Plan.md` in the same folder as the requirements, testing plan, and technical design files.
4. To create the test implementation plan, use the guidance provided in `../../templates/change-documentation/04-Test_Implementation_Plan.md`.
5. If while creating this file, you realize that a requirement or technical design decision is missing, update the relevant earlier document and clearly inform the user.

## Development Implementation Plan
1. After creating the test implementation plan, create the development implementation plan for the change. It should describe how the production code and any supporting configuration, migrations, deployment, and operational changes will be implemented.
2. The development implementation plan must reference the testing plan and test implementation plan, and should add or update tests with each meaningful behavior change.
3. Create the file `05-Dev_Implementation_plan.md` in the same folder as the other specification files.
4. To create the development implementation plan, use the guidance provided in `../../templates/change-documentation/05-Dev_Implementation_plan.md`.
5. If while creating this file, you realize that a requirement, technical design decision, or test implementation detail is missing, update the relevant earlier document and clearly inform the user.

## Final Review
1. Take a look at all the files created in the specification package and review them for completeness and accuracy in this order: `00-Business_Discussions.md`, `01-Requirements.md`, `02-Testing_plan.md`, `03-Technical_Design.md`, `04-Test_Implementation_Plan.md`, and `05-Dev_Implementation_plan.md`.
2. If you notice any missing information or inconsistencies, ask the user for clarification and update the files accordingly. Make sure to inform the user about any changes made to the files.
