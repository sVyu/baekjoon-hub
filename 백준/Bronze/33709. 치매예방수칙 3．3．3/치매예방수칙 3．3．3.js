const fs = require('fs');
const inputData = fs.readFileSync(0, 'utf-8').trim().split('\n');
// console.log(inputData);

// const n = inputData[0];
const sign_arr = ['.', '|', ':', '#'];

const result = sign_arr.reduce(
  (acc, curr) => {
    const ans = [];
    for (let str of acc) ans.push(str.split(curr));
    return ans.flat();
  },
  [inputData[1]]
);

const ans = result.map(Number).reduce((acc, curr) => acc + curr, 0);
console.log(ans);