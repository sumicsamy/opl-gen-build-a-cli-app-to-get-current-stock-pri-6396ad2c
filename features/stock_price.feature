Feature: Real-time Stock Price Retrieval
  As a user, I want to retrieve current stock prices,
  so that I can make informed investment decisions.

Scenario: Check Stock Price
  Given the user provides a valid stock ticker
  When the user runs the command 'stock-price [ticker]'
  Then the app should display the current price

Scenario: Handle Invalid Input
  Given the user provides an invalid stock ticker
  When the user runs the command 'stock-price [invalid_ticker]'
  Then the app should display an error message

Scenario: Display Historical Data
  Given the user provides a valid stock ticker
  When the user runs the command 'stock-price --history [ticker]'
  Then the app should display historical price data

Scenario: Cross-Platform Compatibility
  Given the app is installed on different operating systems
  When the user runs the command on any OS
  Then the app should function correctly and display prices