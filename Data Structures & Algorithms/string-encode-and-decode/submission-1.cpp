class Solution {
public:

    string encode(vector<string>& strs) {
        string encoder = "";
        for(string s : strs){
            encoder += to_string(s.size()) + '@' + s;
        }
        return encoder;
    }

    vector<string> decode(string s) {
        vector<string> ans;
        int i = 0;
        while(i < s.size()){
            int j = i;
            while(s[j] != '@'){
                j++;
            }
            int l = stoi(s.substr(i,j-i));
            j++;
            string k = s.substr(j,l);
            ans.push_back(k);
            i = j + l;
        }
        return ans;
    }
};
