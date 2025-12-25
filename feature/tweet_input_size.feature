Feature: Tweet Input Size Configuration
  The tweet input text box should use consistent height and character limits
  as defined in the shared configuration.

  Scenario: Tweet input uses configured dimensions
    Given the app_api.py frontend is loaded
    When the user views the tweet input fields
    Then each text input should have max_chars set to MAX_TEXT_LENGTH (280)
    And each text input should have height set to DEFAULT_TEXT_HEIGHT (100)
