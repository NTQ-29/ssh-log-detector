## Run the live demo on Ubuntu

These commands assume the repo is at `~/ssh-log-detector`, the path used
by the `systemd` user service. The demo uses synthetic journal entries.

### Install and start the service

```bash
mkdir -p ~/.config/systemd/user
cp -i systemd/ssh-log-detector.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user start ssh-log-detector.service
systemctl --user status ssh-log-detector.service --no-pager
```

### Send test events and check the alert

```bash
for attempt in {1..5}; do
    logger -t ssh-detector-demo 'Failed password for invalid user demo from 192.0.2.10 port 54321 ssh2'
done

journalctl --user -u ssh-log-detector.service -n 10 --no-pager
```

On a fresh service start, expect one alert for `192.0.2.10` after the
fifth event. To stop the service, run:

```bash
systemctl --user stop ssh-log-detector.service
```
