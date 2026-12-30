#include <iostream>
#include <vector>
#include <string>
#include <sstream>

using namespace std;

// Simple FIFO Page Replacement Simulator
void simulateFIFO(int framesCount, const vector<int>& pages) {
    vector<int> frames;
    int faults = 0;
    int nextReplace = 0;

    cout << "{\"algorithm\":\"FIFO\",\"frames\":" << framesCount << ",\"steps\":[";

    for (size_t i = 0; i < pages.size(); ++i) {
        int page = pages[i];
        bool hit = false;

        for (int f : frames) {
            if (f == page) {
                hit = true;
                break;
            }
        }

        if (!hit) {
            faults++;
            if ((int)frames.size() < framesCount) {
                frames.push_back(page);
            } else {
                frames[nextReplace] = page;
                nextReplace = (nextReplace + 1) % framesCount;
            }
        }

        cout << "{\"page\":" << page << ",\"hit\":" << (hit ? "true" : "false") << ",\"frames\":[";
        for (size_t j = 0; j < frames.size(); ++j) {
            cout << frames[j] << (j + 1 < frames.size() ? "," : "");
        }
        cout << "]}";
        if (i + 1 < pages.size()) cout << ",";
    }

    cout << "],\"page_faults\":" << faults << "}" << endl;
}

int main(int argc, char* argv[]) {
    int frames = 3;
    vector<int> pages = {7, 0, 1, 2, 0, 3, 0, 4};

    if (argc >= 3) {
        frames = stoi(argv[1]);
        pages.clear();
        stringstream ss(argv[2]);
        string item;
        while (getline(ss, item, ',')) {
            pages.push_back(stoi(item));
        }
    }

    simulateFIFO(frames, pages);
    return 0;
}
