
# Compiler configuration
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -Wpedantic -O2

# Source and input files
SRC = src/text_encoder.cpp
INPUT = examples/input.txt

# Cross-platform configuration
ifeq ($(OS),Windows_NT)
    TARGET = text_encoder.exe
    RUN = .\$(TARGET)
    CLEAN = if exist $(TARGET) del /Q $(TARGET)
else
    TARGET = text_encoder
    RUN = ./$(TARGET)
    CLEAN = rm -f $(TARGET)
endif

# Default build target
all: $(TARGET)

# Compile the application
$(TARGET): $(SRC)
	$(CXX) $(CXXFLAGS) $(SRC) -o $(TARGET)

# Build and run the application
run: $(TARGET)
	$(RUN) $(INPUT)

# Run automated functional tests
test: $(TARGET)
	python -m unittest discover -s tests -v

# Remove generated executable
clean:
	$(CLEAN)

# Display available commands
help:
	@echo Available commands:
	@echo make       - Build the application
	@echo make run   - Build and run the application
	@echo make test  - Run automated tests
	@echo make clean - Remove generated files
	@echo make help  - Display available commands

.PHONY: all run test clean help
