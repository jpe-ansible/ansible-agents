# Changelog

## [0.13.1](https://github.com/jpe-ansible/ansible-agents/compare/v0.13.0...v0.13.1) (2027-01-02)


### Performance Improvements

* **site:** read no secrets in a baseline-only run ([#47](https://github.com/jpe-ansible/ansible-agents/issues/47)) ([69dc496](https://github.com/jpe-ansible/ansible-agents/commit/69dc496a712d262796bde535a7d525bf2bc57bed))

## [0.13.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.12.0...v0.13.0) (2027-01-02)


### Features

* **agent-sandbox:** open the coding jobs for the work loop's certificate ([#45](https://github.com/jpe-ansible/ansible-agents/issues/45)) ([be77610](https://github.com/jpe-ansible/ansible-agents/commit/be776109fdc241d3a02860721569910b89ba9b87))

## [0.12.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.11.2...v0.12.0) (2026-12-31)


### Features

* **baseline:** cover the remaining agent guests ([#39](https://github.com/jpe-ansible/ansible-agents/issues/39)) ([0bce16c](https://github.com/jpe-ansible/ansible-agents/commit/0bce16cb538ddaa1f66fc8f9f62b8bbc94c8fc2d))

## [0.11.2](https://github.com/jpe-ansible/ansible-agents/compare/v0.11.1...v0.11.2) (2026-12-31)


### Bug Fixes

* **ansible:** read host facts in every run ([#41](https://github.com/jpe-ansible/ansible-agents/issues/41)) ([85eb618](https://github.com/jpe-ansible/ansible-agents/commit/85eb618c350ebd334c0d078f3e21b68a467e1570))

## [0.11.1](https://github.com/jpe-ansible/ansible-agents/compare/v0.11.0...v0.11.1) (2026-12-30)


### Bug Fixes

* **agent_sandbox:** read public source from GitHub ([#36](https://github.com/jpe-ansible/ansible-agents/issues/36)) ([fee848f](https://github.com/jpe-ansible/ansible-agents/commit/fee848f72fc3382e7eb73cf02baa1a34913b60ef))

## [0.11.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.10.1...v0.11.0) (2026-12-30)


### Features

* add agent-exec runtime play ([#37](https://github.com/jpe-ansible/ansible-agents/issues/37)) ([2de5796](https://github.com/jpe-ansible/ansible-agents/commit/2de5796be3ceca2f9e2872d8c27c1274d55815d3))

## [0.10.1](https://github.com/jpe-ansible/ansible-agents/compare/v0.10.0...v0.10.1) (2026-12-29)


### Bug Fixes

* **herdr:** fetch the published packages of the flake ([#34](https://github.com/jpe-ansible/ansible-agents/issues/34)) ([b093cc9](https://github.com/jpe-ansible/ansible-agents/commit/b093cc93f24a59fd9c9ccadad6e1bdd8f974c9b4))

## [0.10.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.9.0...v0.10.0) (2026-12-29)


### Features

* deploy the herdr runtime on its NixOS guest ([#28](https://github.com/jpe-ansible/ansible-agents/issues/28)) ([2b65246](https://github.com/jpe-ansible/ansible-agents/commit/2b65246dd9fbfdd926ea256d74cd005383216b90))

## [0.9.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.8.0...v0.9.0) (2026-12-29)


### Features

* upgrade the packages of our guests with their own playbook ([#31](https://github.com/jpe-ansible/ansible-agents/issues/31)) ([ea86e5c](https://github.com/jpe-ansible/ansible-agents/commit/ea86e5ce6479431eb8cb85911d9fe3f4cb2a8b90))

## [0.8.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.7.0...v0.8.0) (2026-12-29)


### Features

* set the git identity of the agent guest ([#29](https://github.com/jpe-ansible/ansible-agents/issues/29)) ([2db231d](https://github.com/jpe-ansible/ansible-agents/commit/2db231dcc5ce06b186a63d6727b5fb5ae0bb3114))

## [0.7.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.6.0...v0.7.0) (2026-12-27)


### Features

* **agent_guest:** hand over the admin login of Cribl Edge ([#24](https://github.com/jpe-ansible/ansible-agents/issues/24)) ([468abcf](https://github.com/jpe-ansible/ansible-agents/commit/468abcfc799cbfe385a8ea539fbcd60adb9b8790))

## [0.6.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.5.0...v0.6.0) (2026-12-25)


### Features

* **agent-sandbox:** let jobs return a patch instead of publishing ([3babaed](https://github.com/jpe-ansible/ansible-agents/commit/3babaed1ffaf7b17963f44cf0a9f5ecab02fc839))
* **agent-sandbox:** return the change of a job as a patch ([#21](https://github.com/jpe-ansible/ansible-agents/issues/21)) ([3babaed](https://github.com/jpe-ansible/ansible-agents/commit/3babaed1ffaf7b17963f44cf0a9f5ecab02fc839))

## [0.5.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.4.0...v0.5.0) (2026-12-25)


### Features

* **openhands:** run the coder at the highest effort of its model ([#18](https://github.com/jpe-ansible/ansible-agents/issues/18)) ([6e90652](https://github.com/jpe-ansible/ansible-agents/commit/6e90652afc8e4522378ff1c99c61d4c489aa2d96))

## [0.4.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.3.1...v0.4.0) (2026-12-25)


### Features

* **openhands:** let conversations fetch test tools from PyPI ([#16](https://github.com/jpe-ansible/ansible-agents/issues/16)) ([25f0d00](https://github.com/jpe-ansible/ansible-agents/commit/25f0d00b41c153c34cda86e1de5581cd77dcb5f2))

## [0.3.1](https://github.com/jpe-ansible/ansible-agents/compare/v0.3.0...v0.3.1) (2026-12-25)


### Bug Fixes

* **openhands:** retire the forced-failure check's shorter profile name ([#14](https://github.com/jpe-ansible/ansible-agents/issues/14)) ([74e049b](https://github.com/jpe-ansible/ansible-agents/commit/74e049bae68cba7c11f2ef8dad2a518319d02e6e))

## [0.3.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.2.0...v0.3.0) (2026-12-25)


### Features

* **openhands:** give the coder a profile with the role's current settings ([#12](https://github.com/jpe-ansible/ansible-agents/issues/12)) ([e2e91ae](https://github.com/jpe-ansible/ansible-agents/commit/e2e91aee7641b0e473eb8bb8b8658f8f71c6a09e))

## [0.2.0](https://github.com/jpe-ansible/ansible-agents/compare/v0.1.3...v0.2.0) (2026-12-24)


### Features

* check that every default and value renders ([#10](https://github.com/jpe-ansible/ansible-agents/issues/10)) ([8ad1e81](https://github.com/jpe-ansible/ansible-agents/commit/8ad1e81aac1a5ea9a07c46af0a3397d1169354f3))

## [0.1.3](https://github.com/jpe-ansible/ansible-agents/compare/v0.1.2...v0.1.3) (2026-12-24)


### Bug Fixes

* **ansible:** print the time of each task, bound a hanging one, refuse scripts ([#7](https://github.com/jpe-ansible/ansible-agents/issues/7)) ([d7d60a2](https://github.com/jpe-ansible/ansible-agents/commit/d7d60a2edf7652f4b926602439351af2ce6c0944))
* **sandbox:** keep the OpenShell gateway switched off ([#8](https://github.com/jpe-ansible/ansible-agents/issues/8)) ([44de3b6](https://github.com/jpe-ansible/ansible-agents/commit/44de3b6e284eff6641a0edcfd5308fa103cf707b))

## [0.1.2](https://github.com/jpe-ansible/ansible-agents/compare/v0.1.1...v0.1.2) (2026-12-24)


### Bug Fixes

* **agents:** give the sandbox its ingress address and read the deny list over git ([#5](https://github.com/jpe-ansible/ansible-agents/issues/5)) ([4a2bde9](https://github.com/jpe-ansible/ansible-agents/commit/4a2bde90cb9f701de8b32c25b1c027a5a0e2b65d))

## [0.1.1](https://github.com/jpe-ansible/ansible-agents/compare/v0.1.0...v0.1.1) (2026-12-24)


### Bug Fixes

* **agents:** run without the task queue while its login is missing ([#3](https://github.com/jpe-ansible/ansible-agents/issues/3)) ([4b50633](https://github.com/jpe-ansible/ansible-agents/commit/4b50633df408c914eb5fc704190691ef333cfefe))

## 0.1.0 (2026-12-24)


### Features

* **agents:** deploy the agent sandbox, OpenHands, OpenShell and the agent guests ([#1](https://github.com/jpe-ansible/ansible-agents/issues/1)) ([60762b4](https://github.com/jpe-ansible/ansible-agents/commit/60762b45be585fa5ae561a1e2cd785c608563add))
