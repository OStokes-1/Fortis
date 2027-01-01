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

## 4:
which model to test with 
-what i decided: Qwen3.5 2b for all 5 labs and evaluation 
-who this helps: an analyst with a normal pc and no nividia graphics card because fortis has to run on the CPU
what else did i look at: the 4b, which is recomended by fortis but being a larger model the responses are slower on my CPU. the 1.5b coder which is made for checking code and gave me an error when i attempted to use it on 22 december
-why this was chosen: it is quick enough on my pc . i also have to run 30 questions three times before my changes and 3 times after so a slower model would take too long 
-the downside: it makes mistakes. making a report failed because it got the JSON wrong twice a larger model might acheive a better result but i have not tested that due to processing and time limitations

## 5 manual changes to the ai alerts
- what i decided: to manually adjust the fake alerts 
- who this helps: myself
- why this was chosen: this was chosen as it would take significantly more time to adjust my prompt perfectly to acheive what i would like however it was useful to make a framework for the alerts so i could adjust them later

## 6:
- what i decided: i am going to manually review the answers provided by the evaluation of the questions.json 
- who this helps: the evaluation of the ai's answers
- why this was chosen: because the in accuracies already exhibited by local open sourtce ai's are not outweighed by the time savings i would receive with AI marking 
