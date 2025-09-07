def main():
    print("Hello, World!")
    print("This is our main file.")
    print("The result of the perceptron input is: ", perceptron_input([1, 2, 3], [0.1, 0.2, 0.3], 0.4))

def perceptron_input(inputs, weights, bias):
    """
    Calculate the perceptron input.
    :param inputs: list of input values
    :param weights: list of weights corresponding to the inputs
    :param bias: bias value
    :return: the result of the weighted sum of inputs plus the bias
    """
    weighted_sum = sum(i * w for i, w in zip(inputs, weights))
    return weighted_sum + bias

def perceptron_output(inputs, weights, bias):
    """
    Calculate the perceptron output.
    :param inputs: list of input values
    :param weights: list of weights corresponding to the inputs
    :param bias: bias value
    :return: the output of the perceptron
    """
    return 1 if perceptron_input(inputs, weights, bias) >= 0 else 0

if __name__ == "__main__":
    main()