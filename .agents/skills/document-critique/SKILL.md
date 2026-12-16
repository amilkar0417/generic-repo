---
name: document-critique
description: "Review a list of documents already created critically to determine if they should be changed or improved."
argument-hint: "Provide the path where the documents are stored."
---

# Review documents

Use supplied documents or locate them from context. Ask for the location if
unclear. Follow the requested order, declared sequence or dependencies.
Otherwise use a stable filename order.

### Defining the loop
For each one of the documents do this:
- Read the document. Determine if there are abinguities or gaps in the document.
- Only ask relevant questions. Look at the section "How to judge questions" to determine which questions are relevant and which ones are NOT.
- Inform the user if you have clarifying questions that would help you better understand the document, or make inconsistencies or abiguities in the document more clear. Ask the user if he would like to answer those questions
- If the user says yes, then ask the questions.
  - For each question you ask, you must also provide a recommendation based on the existing system and the rest other documents. 1 question = 1 recommendation.
  - The user will reply with one of these options:
    - Reject your recommendation - answer your questions to get to a differnt solution.
    - Approve your recommendation - No need to answer questions.
  - Proceed to implement the changes based on the user answers to your questions.
  - Propagate approved changes to affected documents.
- If the user says no, then do not ask the questions and tell the user that you won't make any questions because you do not have the information needed to make the changes
- AFTER you implement the changes, you must read the file again and check for new gaps or ambiguities and repeat the process of judging the questions, asking relevant questions, offering recommendations, getting input from the user and implementing the changes. This must be done until you find no more gaps or ambiguities.
- If you review a file and find no gaps or ambiguities or relevant questions to ask, your MUST let the user know what file you read and that you did not find anything for that file.
- Move to the next document in the loop

# How to Judge questions
## Relevant Questions:
A question is relevant only if all of the following are true:

1. The answer is necessary to implement, test, or validate the current document.
2. The current document is the correct place to resolve the question.
3. The answer cannot be reasonably inferred from existing documents or system conventions.
4. Leaving it unanswered would create multiple materially different implementations.
5. The question is not merely a preference, optimization, or future enhancement.

## Not relevant question:
A question is NOT relevant only when:
- it concerns implementation detail delegated to a later technical document;
- it can be answered by an existing project convention;
- it does not change the acceptance criteria, architecture, behavior, or tests;
- it is only a possible future enhancement;
- it is asking for information that will become available during implementation;
- it is caused solely by a clarification added after the review began.