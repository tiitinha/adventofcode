use std::fs;
use std::collections::HashMap;

fn main() {
    let data = fs::read_to_string("../input.txt")
	.expect("should have been able to read the file");

    let trimmed_data = data.trim();

    let splitted: Vec<i32> = trimmed_data.split("\n").map(|val| val.parse::<i32>().unwrap()).collect();

    let mut counts = HashMap::new();

    for key in splitted {
	counts.entry(key).and_modify(|value| *value += 1).or_insert(1);
    }

    let mut ordered_counts = counts.iter().collect::<Vec<_>>();
    ordered_counts.sort_by(|a, b| b.1.cmp(a.1));

    let mut small = 1;
    let mut big = 1;
    let l = ordered_counts.len();
    
    for i in 0..3 {
	small *= ordered_counts[i].0;
	big *= ordered_counts[l - 1 - i].0;
    }

    println!("{small}, {big}")
}
