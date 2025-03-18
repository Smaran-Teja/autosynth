# Getting started
1. Add a `config.json` file with default requirements. File should looks something like this:
```
{
    "OPENAI_API_KEY": ...,    
    "BASE_NUM_ATTEMPTS": 3/...,
    "CACHE_FLAG": false/true,
    "SHOW_GPT_CONTENT": true/false, 
    "IMPORTS": ["", ...]
}
```
2. run `pip install setuptools`

3. run `python3 setup.py bdist_wheel sdist` 

4. run `pip install .`

4. run `make finance` to run the finance example directly



