#include <algorithm>
#include <cstdio>
#include <vector>
int main() {
    int n;
    if (std::scanf("%d", &n) != 1) return 1;
    std::vector<long long> values(n);
    for (auto &x : values) std::scanf("%lld", &x);
    for (auto &x : values) {
        long long b;
        std::scanf("%lld", &b);
        x -= b;
    }
    std::sort(values.begin(), values.end());
    long long answer = 0;
    for (int i = 0; i < n;) {
        int j = i + 1;
        while (j < n && values[j] == values[i]) ++j;
        long long count = j - i;
        answer += count * (count - 1) / 2;
        i = j;
    }
    std::printf("%lld\n", answer);
}
