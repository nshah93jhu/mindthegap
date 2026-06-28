# Getting Started with Anaconda
## Prerequisites
Install Anaconda application: https://www.anaconda.com/download 

From the Anaconda navigator, launch the Anaconda command prompt.
<img width="1020" height="491" alt="image" src="https://github.com/user-attachments/assets/29b1c773-fcef-418a-806f-27125423e644" />

## Using Shared Environment
Create the new conda environment using the following command: `conda env create --file environment.yml`

Additional documentation is [here](https://docs.conda.io/projects/conda/en/latest/commands/env/create.html).

Then, you need to connect the conda environment to VSCode. This documentation thoroughly explains how to do it: https://www.pyexa.com/how-to-use-anaconda-python-environment-in-vscode-step-by-step-with-fixes/

## Additional Notes
Any changes to the conda environment (i.e. addition of new libraries, etc.) requires a new push to this environment.yml file so that all team members can have a consistent development environment.
