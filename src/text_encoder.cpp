
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <cmath>
#include <cctype>
#include <stdexcept>
#include <utility>

class MatrixTextEncoder {
private:
    std::string processedText;
    std::size_t rows = 0;
    std::size_t columns = 0;
    std::vector<std::string> matrix;

public:
    // Read text and remove whitespace characters.
    void loadFile(const std::string& filename) {
        std::ifstream inputFile(filename);

        if (!inputFile.is_open()) {
            throw std::runtime_error(
                "Unable to open input file: " + filename
            );
        }

        processedText.clear();
        matrix.clear();
        rows = 0;
        columns = 0;

        char character;

        while (inputFile.get(character)) {
            if (!std::isspace(
                    static_cast<unsigned char>(character))) {
                processedText += character;
            }
        }

        if (inputFile.bad()) {
            throw std::runtime_error("Error reading input file.");
        }
    }

    // Calculate matrix dimensions without losing characters.
    void calculateDimensions() {
        const std::size_t length = processedText.size();

        if (length == 0) {
            rows = 0;
            columns = 0;
            return;
        }

        const double root =
            std::sqrt(static_cast<double>(length));

        rows = static_cast<std::size_t>(std::floor(root));
        columns = static_cast<std::size_t>(std::ceil(root));

        if (rows * columns < length) {
            ++rows;
        }
    }

    // Populate the matrix in row-major order.
    void generateMatrix() {
        calculateDimensions();

        matrix.assign(rows, std::string(columns, ' '));

        std::size_t index = 0;

        for (std::size_t row = 0; row < rows; ++row) {
            for (std::size_t column = 0;
                 column < columns; ++column) {

                if (index < processedText.size()) {
                    matrix[row][column] =
                        processedText[index++];
                }
            }
        }
    }

    // Display processed text and generated matrix.
    void displayResult() const {
        std::cout << "\n=== Matrix-Based Text Encoder ===\n";

        std::cout << "Processed text: "
                  << processedText << '\n';

        std::cout << "Text length: "
                  << processedText.size() << '\n';

        std::cout << "Rows: " << rows << '\n';
        std::cout << "Columns: " << columns << '\n';

        if (processedText.empty()) {
            std::cout << "\nInput text is empty.\n";
            return;
        }

        std::cout << "\nGenerated matrix:\n";

        for (const auto& row : matrix) {
            std::cout << row << '\n';
        }
    }

    // Return the processed text.
    const std::string& getProcessedText() const {
        return processedText;
    }

    // Return matrix dimensions.
    std::pair<std::size_t, std::size_t>
    getDimensions() const {
        return {rows, columns};
    }

    // Return the generated matrix.
    const std::vector<std::string>& getMatrix() const {
        return matrix;
    }
};

int main(int argc, char* argv[]) {
    if (argc > 2) {
        std::cerr << "Usage: " << argv[0]
                  << " [input_file]\n";
        return 1;
    }

    const std::string filename =
        (argc == 2) ? argv[1] : "examples/input.txt";

    try {
        MatrixTextEncoder encoder;

        encoder.loadFile(filename);
        encoder.generateMatrix();
        encoder.displayResult();

    } catch (const std::exception& error) {
        std::cerr << "Error: " << error.what() << '\n';
        return 1;
    }

    return 0;
}
