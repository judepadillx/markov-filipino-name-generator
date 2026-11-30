import random


class MarkovChain():
    def __init__(self, k, seed):
        if not isinstance(k, int):
            raise TypeError()
        elif not k > 0:
            raise ValueError(k)

        self.contexts: dict[str, Context] = {}
        self.k = k
        self.random_seed = seed
        self.start_marker = '^' * k
        self.end_marker = '$'

        random.seed(seed)

    def train(self, names):
        # For each name, count each occurences of next symbols given the sequential occuring contexts
        for name in names:
            # Mark beginning and ending of name
            name = self._mark(name)

            context = name[0:self.k]

            for t in range(self.k, len(name)):
                next_symbol = name[t]

                # Add context metadata if context has not been recorded yet
                if context not in self.contexts:
                    self.contexts[context] = Context()

                # Add next symbol given the context
                self.contexts[context].add_next_symbol(next_symbol)

                # Update context for next iteration
                context = context[1:] + next_symbol

        # Calculate the probabilities
        for context_data in self.contexts.values():
            context_data.update_probabilities()

    def generate_name(self):
        if not self.contexts:
            raise RuntimeError()

        text = self.start_marker

        context = text

        while text[-1] != self.end_marker:
            sample = random.uniform(0, 1)

            cumulative_distribution = self._build_cumulative_distribution(
                context)

            for entry in cumulative_distribution:
                interval = entry['interval']
                symbol = entry['symbol']

                if interval['min'] <= sample and sample < interval['max']:
                    text += symbol
                    break

            # Update context for the next iteration
            context = context[1:] + text[-1]

        return self._strip_mark(text)

    def generate_names(self, n):
        return [self.generate_name() for _ in range(n)]

    def _build_cumulative_distribution(self, context):
        """Using inverse transform sampling, this builds a cumulative distribution for all possible next symbol given a context"""
        cumulative_distribution: list[dict] = []
        min_range = 0
        max_range = 0

        for symbol, symbol_data in self.contexts[context].next_symbols.items():
            # Calculate max range by getting the current cumulative probability
            max_range = min_range + symbol_data.probability

            # Construct the current cumulative distribution
            current = {
                'interval': {
                    'min': min_range,
                    'max': max_range
                },
                'symbol': symbol
            }

            cumulative_distribution.append(current)

            # Update min range for next iteration
            min_range = max_range

        return cumulative_distribution

    def _mark(self, text):
        # Mark beginning and ending of text
        return self.start_marker + text + self.end_marker

    def _strip_mark(self, text: str):
        # Remove beginning and ending marks of text
        return text.removeprefix(self.start_marker).removesuffix(self.end_marker)


class Context():
    def __init__(self):
        self.occurence: int = 0
        self.next_symbols: dict[str, Symbol] = {}

    def add_next_symbol(self, next_symbol):
        self.occurence += 1

        if next_symbol not in self.next_symbols:
            self.next_symbols[next_symbol] = Symbol()

        self.next_symbols[next_symbol].increment_occurence()

    def update_probabilities(self):
        for symbol_data in self.next_symbols.values():
            symbol_data.update_probability(self.occurence)


class Symbol():
    def __init__(self):
        self.occurence: int = 0
        self.probability: float = 0

    def increment_occurence(self):
        self.occurence += 1

    def update_probability(self, context_occurence: int):
        self.probability = self.occurence / context_occurence
