# SSH Log Detector

Detects five failed SSH logins from the same IP within five minutes in a sample log file.

## Run the demo

```bash
python3 detector.py
```

With the included sample, expect one alert for `192.0.2.10`.

## Run the tests

```bash
python3 -m unittest discover -v
```

The tests cover the five-minute cutoff, a burst one second outside it,
and a burst after an isolated failure.
