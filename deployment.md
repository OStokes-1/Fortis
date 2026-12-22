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
-why did this happen: a fresh install of Fortis has no AI model selected
-the fix: workaround only: started Fortis directly with `.venv\Scripts\python.exe desktop\app.py` this allowed me to select the 2B model and then ran the tests again. 
-how this was tested: Fortis opened and ran with the 2B model however unsuccesfully handled a prompt due to an unrelated issue.

## issue 4:

-what happened: The application crashed during model loading with Windows error codes 0xc000001d (STATUS_ILLEGAL_INSTRUCTION) and 0xe06d7363 when attempting to load a llama-cpp-python model on Windows 11 with Ryzen 7 5700X processor.
-why did this happen: 
AVX-512 support is missing - The Ryzen 7 5700X does NOT support AVX-512 (this is a Zen 2 architecture limitation)
Pre-built wheels were compiled with AVX-512 instructions - Some newer llama-cpp-python wheels may include AVX-512 optimizations that aren't available on your processor
Instruction set detection failure - The system's instruction set detection mechanism isn't properly identifying which instruction sets are actually available
-the fix:
Forced CPU-only installation with explicit compatibility - Used --no-binary :all: flag to force compilation against local CPU capabilities
Clean reinstall - Uninstalled all existing llama-cpp-python packages and cleared pip cache
Used CPU-specific wheel sources - Installed from CPU-optimized wheels rather than potentially AVX-512 enabled binaries
-how this was tested:
Verified Python architecture shows 64bit, WindowsPE
Confirmed successful installation with proper instruction set detection
Tested model loading with small test models (ggml-small.bin) without crashes
Ran self-tests to verify functionality works correctly
Confirmed the application can now load and use the AI engine without system crashes