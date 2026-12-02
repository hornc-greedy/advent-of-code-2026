use std::collections::HashMap;
use std::fs;

fn part1(input: &str) -> i64 {
    let colors = "roygbv";
    let mut start = 0;
    let mut total = 0;

    for color in input.trim().chars() {
        let index = colors.find(color).unwrap() as i64;
        let diff = index - start;
        let pos = diff;
        let neg = 6 + (diff);
        if (diff) > 0 {
            total += pos;
        } else if (diff) < 0 {
            total += neg;
        } else {
            total += 6
        }
        start += diff
    }
    total
}

fn part2(input: &str) -> i64 {
    let colors = "roygbv";
    let mut counts: HashMap<char, i64> = HashMap::new();
    for color in input.trim().chars() {
        let old = *counts.get(&color).unwrap_or(&0);
        counts.insert(color, old + 1);
    }

    let mut start = 0;
    let mut total = 0;

    for _ in input.trim().chars() {
        let mut best_color = 'r';
        let mut best_index = 0;
        let mut best_distance = 0;

        for color in colors.chars() {
            let count = *counts.get(&color).unwrap_or(&0);
            let index = colors.find(color).unwrap() as i64;
            let diff = index - start;
            let mut distance = 6;
            if diff > 0 {
                distance = diff;
            } else if diff < 0 {
                distance = 6 + diff;
            }
            if count > 0 && distance > best_distance {
                best_color = color;
                best_index = index;
                best_distance = distance;
            }
        }

        let old = *counts.get(&best_color).unwrap_or(&0);
        counts.insert(best_color, old - 1);
        total += best_distance;
        start = best_index;
    }
    total
}

fn main() {
    let path = format!(
        "{}/../inputs/{}.txt",
        env!("CARGO_MANIFEST_DIR"),
        env!("CARGO_BIN_NAME")
    );
    let input = fs::read_to_string(&path).unwrap_or_else(|err| panic!("{path}: {err}"));
    println!("Part One: {}", part1(&input));
    println!("Part Two: {}", part2(&input));
}

#[cfg(test)]
mod tests {
    use super::*;

    fn read_example() -> String {
        let path = format!(
            "{}/../inputs/{}_example.txt",
            env!("CARGO_MANIFEST_DIR"),
            env!("CARGO_BIN_NAME")
        );
        fs::read_to_string(&path).unwrap_or_else(|err| panic!("{path}: {err}"))
    }

    #[test]
    fn part1_example() {
        assert_eq!(part1(&read_example()), 16);
    }

    #[test]
    fn part2_example() {
        assert_eq!(part2(&read_example()), 25);
    }
}
