package main

import (
	"fmt"
	"io"
	"log"
	"os"
)

func part1(input string) int {
	panic("not implemented")
}

func part2(input string) int {
	panic("not implemented")
}

func main() {
	input, err := io.ReadAll(os.Stdin)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("Part One:", part1(string(input)))
	fmt.Println("Part Two:", part2(string(input)))
}
