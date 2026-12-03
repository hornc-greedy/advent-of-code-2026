package main

import (
	"fmt"
	"io"
	"log"
	"os"
	"strings"
)

func part1(input string) int {
	inputTrim := strings.TrimSpace(input)
	lines := strings.Split(inputTrim, "\n")
	h := len(lines)
	b := len(lines[0])
	counter := 0
	for z, row := range lines {
		for s := range row {
			if lines[z][s] != '#' {
				continue
			}
			for d := 1; d <= min((h-1)-z, (b-1)-s); d++ {
				if lines[z][s+d] == '#' && lines[z+d][s] == '#' && lines[z+d][s+d] == '#' {
					counter++
				}
			}
		}
	}
	return counter
}

func part2(input string) int {
	inputTrim := strings.TrimSpace(input)
	lines := strings.Split(inputTrim, "\n")
	h := len(lines)
	b := len(lines[0])
	counter := 0
	for z, row := range lines {
		for s := range row {
			if lines[z][s] != '#' {
				continue
			}
			for dz := 0; dz <= s; dz++ {
				for ds := 1; ds <= min((h-1)-z-dz, (b-1)-s); ds++ {
					if lines[z+dz][s+ds] == '#' && lines[z+dz+ds][s+ds-dz] == '#' && lines[z+ds][s-dz] == '#' {
						counter++
					}
				}
			}
		}
	}
	return counter
}

func main() {
	input, err := io.ReadAll(os.Stdin)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("Part One:", part1(string(input)))
	fmt.Println("Part Two:", part2(string(input)))
}
