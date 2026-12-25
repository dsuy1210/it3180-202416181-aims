# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.0] - 2026-12-25

### Added
- `Cart.sort_by_title()` and `Cart.sort_by_cost()` with unit tests.
- `search_by_category()` in `aims/search.py` with unit test.

## [1.0.1] - 2026-12-25

### Fixed
- Make `search_by_title()` case-insensitive (Fixes #20).

## [1.0.0] - 2026-12-25

### Added
- `aims` package structure (`dvd.py`, `cart.py`, `search.py`).
- `Cart.print_cart()` with empty-cart handling.
- `search_by_title()` in `aims/search.py`.
- `Cart.total_cost_with_discount()` with percent range validation (0–100).
- Unit tests in `tests/test_cart.py` (4 tests).
- Pull request template (`.github/pull_request_template.md`), `docs/use-case.md`, and Lab 01–03 discussion answers.
- Vietnamese message when adding a DVD to cart.

### Fixed
- Cart limit off-by-one bug that accepted the 21st DVD beyond `MAX_NUMBERS_ORDERED` (#6).
- Discount calculation formula and percentage validation in `Cart.total_cost_with_discount()`.

### Reverted
- Reverted `feature/show-added-title` (PR #11) to keep the simpler Vietnamese add message.
