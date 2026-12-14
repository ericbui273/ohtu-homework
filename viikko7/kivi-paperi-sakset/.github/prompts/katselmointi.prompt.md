---
agent: 'agent'
description: 'Investigate the project code using software engineering design principles and report your findings.'
---
Investigate the code of this project. First make a list of all source code and test files of the project and go through each one. Your review must look at these followings:

- Whether the code follows the object and component design principles in software engineering, including but not limited to encapsulation, cohesion, low coupling, no repetition and unnecessary dependencies, testability, clarity, simplicity.

- The coverage and quality of the tests

- Security, e.g. whether the application is started with the setting debug=True, whether the code has hard-coded secrets and whether user input is validated

The review should cover the whole project and must not be limited to git diff, i.e. the latest changes. Do the review yourself and do not delegate it to a subagent. Do not make any change during the review. Each aspect must be handled in its own section, and if nothing worth remarking is found for some aspect, state it clearly with a justification. Give the evidence (e.g. the file and the lines) and fix suggestion for each of your findings. List all files that were gone through at the end of your report.