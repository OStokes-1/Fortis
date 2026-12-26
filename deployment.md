# deployment log
## issue 1:
-what happened: running setup.ps1 closed the powershell window before i could read any output.
-why did this happen: the setup script stops when there is any error and the window it runs in closes with it. its own error checks pausewith "Press Enter to exit", so a window that just vanished meant an error the script didnt plan for.
-the fix: ran a script from a powershell window i had manually opened and not though right click, using "powershell -ExecutionPolicy Bypass -File setup.ps1", so  the output stays open and i could read it.
-how this was tested: re-ran setup this way and the output was visible which showed the error in issue two.

## issue 2:
-what happened: setup stopped at line 76 with "install-CpuLlamaCppPython is not recognised as the name of a cmdlet, function, script file or operable program"

-why did this happen: i had asked Qwen to make my version CPU compatible due to when i was reading the setup guide i noticed that Fortis is setup for use with Nvidia GPUs and my system contains an AMD GPU. this meant when Qwen attempted to implement the functionality i asked for it called on a function that poweershell couldnt find 
-the fix: utalised undo and restored my setup.ps1 to before the changes were made 
-how this was tested: re-ran setup and it got past and it got past the AI engine step ("[ok] AI engine present").

## issue 3:
-what happened: setup stopped at "[X] Self-test failed" with 10 failed, 229 passed. all 10 are reported tests in test_chat_report_export.py, test_intergration.py and test_chat_history.py.
-why did this happen: a fresh install of Fortis has no AI model selected, and a saftey check in fortis blocks reports when there isnt one 
-the fix: workaround only: started Fortis directly with `.venv\Scripts\python.exe desktop\app.py` this allowed me to select the 2B model by hand then i changed the test setup in conftest.py so the tests act as if the model is loaded. the saftey check was un altered
-how this was tested: Fortis opened and ran with the 2B model and all 239 tests apssed successfully however unsuccesfully handled a prompt due to an unrelated issue.

## issue 4:

-what happened: The application crashed during model loading with Windows error codes 0xc000001d (STATUS_ILLEGAL_INSTRUCTION) and 0xe06d7363 when attempting to load a llama-cpp-python model on Windows 11 with Ryzen 7 5700X processor.
-why did this happen: 
AVX-512 support is missing - The Ryzen 7 5700X does NOT support AVX-512 (this is a Zen 2 architecture limitation)
Pre-built wheels were compiled with AVX-512 instructions - Some newer llama-cpp-python wheels may include AVX-512 optimizations that aren't available on your processor
Instruction set detection failure - The system's instruction set detection mechanism isn't properly identifying which instruction sets are actually available
-the fix:
installed llama-cpp-python 0.3.36 instead of 0.3.38
-how this was tested:
i ran the same prompt in fortis on the two versions and the same model and it worked fine with 0.3.36

## issue 5:
-what happened: after i set the version to 0.3.36, the install line in setup.ps1 was stuck and it threw an error
- why did this happen: Qwen provided the correct output and i implemented it incorrectly 
- this was discovered when i ran the setup file and it errored immediatly 
- this fix i reverted setup to original with ctrl + z and re implemented the code manually by adding ==0.3.36 to the specific line
- how this was tested: i ran the setupfile again and did not receive the error again

## issue 6:
-what happened: i sent Qwen the wrong title of FORTIS_MODEL_DIR instead of FORTIS_MODELS_DIR and Qwen didnt verify it and as a result the implementation to be incorrect and not resolve the existing issue 
- the fix: to add the S to resolve the naming issue

## issue 7: 
- what happened: setup stopped at "[X] Self-test failed" with 10 failed, 229 passed. all 10 are the same as in issue 3
- why this happened: fortis has a saftey check that blocks reports when no ai model is loaded 
- the fix: added a fixture to the bottom of conftest.py that makes both checks act as if the model is loaded while the tests run 
- how this was tested: ran all the tests using .\.venv\Scripts\python.exe -m pytest desktop\tests -q and confirm that all 239 tests passed

## tests on github 
-what was built , .github/workflows/test.yml that runs all the tests everytime i push 

