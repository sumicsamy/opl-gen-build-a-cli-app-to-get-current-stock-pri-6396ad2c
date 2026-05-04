Feature: Check Stock Price
  As an investor
  I want to check the current stock price
  So that I can make informed decisions

  Scenario: Check single stock price
    When I run 'stock-price-checker AAPL'
    Then the app should display the current price of Apple Inc.

  Scenario: Check multiple stock prices
    When I run 'stock-price-checker AAPL MSFT'
    Then the app should display the current prices of Apple Inc. and Microsoft Corp.

  Scenario: Check invalid stock symbol
    When I run 'stock-price-checker INVALID'
    Then the app should display an error message
    And suggest valid stock symbols