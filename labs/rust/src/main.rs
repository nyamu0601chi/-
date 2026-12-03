fn sum(values: &[i64]) -> i64 { values.iter().sum() }
fn main() { println!("{}", sum(&[1,2,3])); }
#[test]
fn test_sum() { assert_eq!(sum(&[1,2,3]),6); }
