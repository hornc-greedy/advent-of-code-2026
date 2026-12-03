package main

import (
	"os"
	"testing"
)

func readExample(t *testing.T) string {
	t.Helper()
	input, err := os.ReadFile("../../../inputs/dayNN_example.txt")
	if err != nil {
		t.Fatal(err)
	}
	return string(input)
}

func TestPart1Example(t *testing.T) {
	if got, want := part1(readExample(t)), 0; got != want {
		t.Errorf("part1(example) = %d, want %d", got, want)
	}
}
