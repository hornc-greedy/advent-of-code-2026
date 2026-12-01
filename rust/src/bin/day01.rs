use std::cmp::Reverse;
use std::collections::HashMap;
use std::fs;

fn count_ids(input: &str) -> Vec<(u64, u64)> {
    let numbers = input.lines();
    let mut number_count: HashMap<u64, u64> = HashMap::new();

    for number in numbers {
        let n: u64 = number.parse().unwrap();
        let old: u64 = *number_count.get(&n).unwrap_or(&0);
        number_count.insert(n, old + 1);
    }
    number_count.into_iter().collect()
}

fn multiply_three_numbers(pairs: Vec<(u64, u64)>) -> u64 {
    let mut result: u64 = 1;
    for pair in &pairs[..3] {
        result *= pair.0;
    }
    result
}

fn part1(input: &str) -> u64 {
    let mut pairs: Vec<(u64, u64)> = count_ids(input);
    pairs.sort_by_key(|pair| Reverse(pair.1));
    multiply_three_numbers(pairs)
}

fn part2(input: &str) -> u64 {
    let mut pairs: Vec<(u64, u64)> = count_ids(input);
    pairs.sort_by_key(|pair| pair.1);
    multiply_three_numbers(pairs)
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
        assert_eq!(part1(&read_example()), 186276);
    }

    #[test]
    fn part2_example() {
        assert_eq!(part2(&read_example()), 193050);
    }
}
