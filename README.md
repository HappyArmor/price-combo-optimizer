# Price Combo Optimizer

A Python tool to find the most cost-effective product combinations under various discount rules, such as "Buy $250, get $30 off". Ideal for maximizing savings on bulk purchases.

## Features

- Supports **threshold-based discounts** (e.g. $15 off $100, $30 off $250, etc.)
- Allows **product repetition**, up to a customizable limit
- Returns **top N best combos** based on effective price
- Built using **Python 3**, **pandas**, and `heapq` for performance
