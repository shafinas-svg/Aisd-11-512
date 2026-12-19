from collections import deque
from string import ascii_lowercase


class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        words = set(wordList)
        if endWord not in words:
            return 0

        words.discard(beginWord)
        queue = deque([(beginWord, 1)])
        while queue:
            word, length = queue.popleft()
            if word == endWord:
                return length

            for i in range(len(word)):
                left, right = word[:i], word[i + 1:]
                for letter in ascii_lowercase:
                    if letter == word[i]:
                        continue
                    new_word = left + letter + right
                    if new_word in words:
                        words.remove(new_word)
                        queue.append((new_word, length + 1))
        return 0
