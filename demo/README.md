# Opening demo: "Same model. Two worlds."

A tiny GPA calculator with one bug. The tests fail.

```
python -m unittest      # 2 failures
python gpa.py           # prints the wrong GPA
```

The prompt for both demos is exactly:

> Find the bug in this project and fix it.

- **Demo A:** paste it into a plain chat window with no files attached.
- **Demo B:** run `claude` inside this folder and paste the same prompt.

(Spoiler for the presenter: `credits_from_code` reads the second-last digit instead of the last one.)
