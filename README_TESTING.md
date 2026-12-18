# Initial validation checklist

- [ ] Run Ruff / formatting checks.
- [ ] Run Home Assistant Hassfest.
- [ ] Run HACS validation.
- [ ] Confirm both RSS URLs return valid RSS XML from the Home Assistant host.
- [ ] Confirm sensor entity IDs after setup.
- [ ] Confirm images are present in feed data where BBC supplies them.
- [ ] Confirm update interval options reload the coordinator.
- [ ] Test one feed failing while the other remains available.
- [ ] Test both feeds failing after a prior successful refresh.
- [ ] Test install and upgrade from a tagged release.
