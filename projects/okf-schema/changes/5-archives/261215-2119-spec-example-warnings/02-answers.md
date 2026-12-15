# Answers

## Verification against main (0.19.0, OKF 0.3)
- W12 message: fixed, the message now interpolates the id (`validator.py` W12).
- W13 on `dashboards/exec-revenue`: gone, the 0.3 spec Appendix uses full URLs.
- W7 on `sources`: deliberate and documented (`lint` leaves `sources`, W7 prints the inline form to write by hand).

## Decision
Close the CR: nothing left to change. User agreed.
