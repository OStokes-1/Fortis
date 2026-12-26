# decisions log

## 1:
use engine version 0.3.36
- what was descided: setup.ps1 always installs llama-cpp-python version 0.3.36
- who this helps: anyone running fortis 
- why this was chosen: this version was used dues to my processor being unable to run the latest version 

## 2:
change the tests
-what i decided: the 10 failing tests act as if the model is loaded without changing the app
- who this helps: a new user of the program
- why this was chosen: tis is chosen as a new user of the app that runs setup.ps1 for the first time will have issues of openning the app as the tests will fail leaving almost a red herring thinking there is an error

## 3:
run tests on github
-what i decided: github runs all the tests everytime i push 
-who this helps: myself
-why this was chosen: to run the test everytime there is a push and pull request to ensure that no error is added by the ai development that will affect a new user and be hidden by my current config.
