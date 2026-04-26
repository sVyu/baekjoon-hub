const fs = require('fs');
const inputData = fs.readFileSync(0, 'utf-8').trim().split('\n');

const [n, k] = inputData[0].split(' ').map(Number);
const s = inputData[1];

let ans = n;
for (let i = 0; i < n - 1; ++i) {
  for (let j = i + 1; j < n; ++j) {
    if (s[i] == s[j] && s[i] != 'X') {
      let res = n - (j - i + 1);
      ans = Math.min(ans, res);

      for (let k = j + 1; k < n; ++k) {
        for (let l = k + 1; l < n; ++l) {
          if (s[k] == s[l] && s[k] != 'X') {
            const double_caled_res = res - (l - k + 1);
            ans = Math.min(ans, double_caled_res);
          }
        }
      }
    }
  }
}
console.log(ans);