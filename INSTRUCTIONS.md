###
## MA52109: Programming for Data Science
## Mock Practical - [25/11/2026] - University of Bath
## Duration: 3 hours, 12:45 pm to 15:45 pm
##
## This mock practical consists of a series of tasks (described below).
##
## The highest mark obtainable for each task is indicated in square 
## brackets, [X]. Marks are allocated following clear, correct, and 
## effective coding. See the separate document on Moodle for marking criteria. 
## A maximum of 100 marks can be obtained if all tasks are completed successfully.
##
## The current directory was cloned by your fork of 
## jfoadi/PracticalMA52109.
## It includes: 
##  - a Python package, `cluster_maker`
##  - `data`, `demo`, and `tests` directories 
##  - a *README.md* file for users of the package. This version is incomplete
##    but contains enough information to enable you to use the package correctly
##  - a file called *pyproject.toml* to create a local running environment to 
##    execute code including `cluster_maker`, 
##  - the present `INSTRUCTIONS.md` file.
##
## Carry out the tasks described below. Task 1 must be carried out first,
## followed by Task 2. The other three tasks can follow Task 2 in any order.
###
##
## Tasks:
##
## 1) Modify one or more files in `cluster_maker` to run successfully the
## only test file available in tests. DO NOT modify the test file itself.
## [30]
##
## 2) The script *cluster_plot.py* in folder `demo` runs without crashing
## with the following command line:
##      python demo/cluster_plot.py data/demo_data.csv
## The script, though, does not do what it was designed to do. For this task
## you must:
##  a. Read and run the demo script.
##  b. Work out what the script is currently doing, and what it was 
##     intended to do.
##  c. Identify and correct the mistakes in the script so that it behaves 
##     as intended. Re-run it to check that it now works correctly.
##  d. Create a file called *EXPLANATION.md* in the project root. In this file:
##      - briefly explain what was wrong with the original script and how you 
##        fixed it;
##      - summarise what the corrected demo script now does.
## [20] 
##
## 3) Create a new Python script, called *interactive_demo.py*, in the folder `demo`.
## Design an interactive demonstration of the `cluster_maker` package aimed at first-year
## undergraduate students with no previous knowledge of clustering.
## The demonstration should allow users to explore the functionality of the package, make
## meaningful choices and visualise the consequences of their choices.
## Your program must integrate functionality from at least three different modules of
## `cluster_maker`. Do not modify any of the existing modules of `cluster_maker`.
## [15]
##
## 4) Create a new Python script, called *cluster_experiment.py*, in the folder `demo`.
## Design and carry out a computational experiment to investigate how the dispersion of 
## simulated two-dimensional data affects the area occupied by clusters identified using 
## K-means. For your experiment, you must use functions from *dataframe_builder.py*, the 
## K-means implementation available in `cluster_maker`, and `ConvexHull` from `scipy.spatial`.
## Present your results graphically and discuss your findings briefly in the file *EXPLANATION.md*.
## Your experiment must be reproducible. Do not modify any of the existing modules of
## `cluster_maker`.
## [15]
##
## 5) Extend the functionality of `cluster_maker` by adding one or more functions to the module ## ## *algorithms.py*, capable of effectively clustering two-dimensional data arranged in regular
## patterns of points like those contained in data files *difficult_data01.csv* and
## *difficult_data02.csv*, available in the folder `data`.
## For the implementation of your clustering algorithm, you are only allowed to use existing
## functionality from `cluster_maker`, NumPy and the Python standard library.
## Your implementation must integrate well with the rest of the package, following its design
## principles and coding style. Particular attention should be paid to the robustness of your
## algorithm, which should be capable of effectively clustering similar patterns beyond the two
## examples provided.
## Once satisfied with your new clustering algorithm, write a Python script, called
## *cluster_difficult.py*, in the folder `demo`, demonstrating the algorithm's effectiveness on
## both datasets.
## [20]
###