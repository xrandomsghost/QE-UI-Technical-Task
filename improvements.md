# What improvements would i make?

## Recommendations
### Use a proper package manager 
Requirements.txt is good for starting but it doesn't cover good development practice. Using UV is faster than venv and you can create virtual environments on the fly.

### Linting
UV has built-in linting and formatting checks so this would be good for that so no need for black and flake8 to be installed separately. 

### Pipeline improvements.
Make the pipeline (where possible) to run tests in parallel so this can produce faster results. 

### Consider using videos.
I haven't used videos in this as GitHub has file limits and i didn't want to risk going over this limit but recording a video where the test has failed would be handy to review results and apply fixes where possible.

### API/validation checks
As i don't have access to the API itself, further checks can be done to make sure the API is giving the right responses too for example making sure it only accepts numbers and not strings. Test for the correct date format.

### Update python version
venv is set to Python 12 which is EoL for active support so updating will be good for security

### Update types of testing
At the moment i have got happy and negative paths but if i had access to say API i would cover it more with regression, functional etc. 

### Using Page Object Model (POM)
Havent used this before so must of the tests are heavily repeated in steps so using POM could reduced this by a lot.

## For considerations
### This page can be updated when the law is changed
Possibly isnt updated often but could be big changes that occur - need to be mindful.

### Naming the tests
They aren't very good.