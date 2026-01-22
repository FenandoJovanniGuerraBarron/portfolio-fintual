Prompt:

You are a junior Python software engineer.

Your task is to design and implement a solution in Python for the following problem.

Problem Statement

Construct a simple Portfolio class that manages a collection of Stock objects.

Assumptions

Each Stock has:

A ticker symbol (e.g. META, AAPL)

A get_current_price() method that returns the last available price

The Portfolio:

Holds current stock positions (stock + quantity owned)

Has a target allocation that represents the desired portfolio distribution

(e.g. 40% META, 60% AAPL)

Requirements

Implement:

A Stock class

A Portfolio class

The Portfolio must include:

A collection of current holdings (ticker → quantity)

A collection of target allocations (ticker → percentage)

Implement a rebalance method that:

Calculates the total current value of the portfolio

Computes the target value for each stock based on the allocation

Determines which stocks should be bought or sold

Calculates the number of shares to trade based on current prices

The rebalance method should return a clear structure (e.g. list of dicts or objects) containing:

ticker

action (BUY or SELL)

quantity

Add clear docstrings and inline comments explaining:

The financial reasoning

The rebalance logic

Any assumptions or simplifications

Output Expectations

Use Python 3

Follow clean, readable, and idiomatic Python style

Include:

Full code implementation

A brief explanation of how the rebalance logic works

An example usage showing:

Sample stock prices

Current holdings

Target allocation

Rebalance output
# portfolio-fintual
