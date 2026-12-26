# Random quote · Python exercise

This began as a GitHub Learning Lab exercise. The starter printed a fixed line. The updated script picks a random nonblank line from the included list or a UTF-8 file you supply.

```sh
python get-quote.py
python -m unittest -v
```

To try your own list, save one quote per line in a file and run `python get-quote.py my-quotes.txt`. Repeated picks are possible.

**What changed** — The default file is resolved relative to the script so it works from a different folder. Four command-line tests cover that behaviour, Unicode, empty input and invalid encoding. The implementation and tests were developed with AI assistance.

<details>
<summary>Original Learning Lab instructions</summary>

# Let's Write a Python Quote Bot!

This repository will get you started with building a quote bot in Python. It's meant to be used along with the [Learning Lab](https://lab.github.com) intro to Python.

When complete, you'll be able to grab random quotes from the command line, like this:

> **$** python get-quote.py
> 
> Keep it logically awesome
> 
> **$** python get-quote.py
> 
> Speak like a human

## Start the Tutorial

You can find your next step in [this repo's issues](../../issues/)!

</details>
