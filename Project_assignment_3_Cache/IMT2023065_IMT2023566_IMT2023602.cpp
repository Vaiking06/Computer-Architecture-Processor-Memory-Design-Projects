#include<bits/stdc++.h>
#include "matplotlibcpp.h"
#define FMT_HEADER_ONLY
#include <fmt/core.h>
#include<fstream>
using namespace std;
namespace plt = matplotlibcpp;

vector<string> colour = {"bo-","go-","ro-","mo-","yo-"};
vector<string> name = {"gcc","gzip","mcf","swim","twolf"};
vector<string> titles(8);
map<string, vector<vector<float>>> readings;

struct heap_node{		//Binary heap datastructure for priority queue implementaion
	string tag;
	int priority;

	heap_node(string a, int p){
		tag = a;
		priority = p;
	}
};

struct Way{			//A block in the cache
	int v;
	string tag;
	string index;
	
	Way(string y){
		v = 0;
		tag = "";
		index = y;
	}	
};

struct Set{			//An entire set of the cache  consists of many blocks
	int number_of_addresses, pri;
	vector<Way*> W;
	string index;
	vector<heap_node*> H;
	map<string,int> NTP;
	map<string, Way*> PTW;
	
	Set(int n, string x){
		number_of_addresses = 0;
		index = x;
		W = vector<Way*>(n);
		H = vector<heap_node*>(n);
		pri = INT_MIN;
		for (int i=0;i<n;i++){
			W[i] = new Way(x);
			H[i] = NULL;
		}
	}
	
	void swap(vector<heap_node*> &A, map<string,int> &NTP, int i, int j){
		heap_node* temp = A[i];
		A[i] = A[j];
		A[j] = temp;
		NTP[A[i]->tag] = i;
		NTP[A[j]->tag] = j;
	}
	void Topdownheapify(vector<heap_node*> &H, map<string,int> &NTP, int i, int n){
		int c=0;
		while (2*i+2 < n){
		        if (H[2*i+1]->priority < H[2*i+2]->priority)
		                c = 2*i + 1;
		        else
		                c = 2*i + 2;
		        if (H[i]->priority > H[c]->priority){
		                swap(H,NTP,i,c);
		                i=c;
		        }
		        else
		                i=n;
		}
		c = 2*i + 1;
		if (c<n && H[i]->priority > H[c]->priority)
		        swap(H,NTP,i,c);

	}
	void Bottomupheapify(vector<heap_node*> &H, map<string,int> &NTP, int i){
		int temp, p=(i-1)/2;
		while (p>=0){
		    	if (H[i]->priority < H[p]->priority){
		        	swap(H,NTP,i,p);
		        	i=p;
		        	p=(i-1)/2;
		    	}
		    	else
		        	p=-1;
		}
	}
	string Deletemin(vector<heap_node*> &H, map<string,int> &NTP, int *n){
		string rtv = H[0]->tag;
		*n = *n-1;
		//cout << *n << "From Delete" << endl;
		swap(H,NTP,0,*n);
		Topdownheapify(H,NTP,0,*n);
		NTP[rtv] = -1;
		return rtv;
	}

	void Increasekey(vector<heap_node*> &H, map<string,int> &NTP, int i, int X, int n){
		H[i]->priority = X;
		Topdownheapify(H,NTP,i, n);
	}
	
	void Add(vector<heap_node*> &H, string tag, int pri, map<string,int> &NTP, int *n){
		heap_node* x = new heap_node(tag, pri);
		NTP[tag] = *n;
		H[*n] = x;
		*n = *n + 1;
		//cout << *n << "From add" << endl;
		Bottomupheapify(H, NTP ,*n-1);
	}
	
	bool check(string TAG){
		//cout << "number of ways is " << W.size() << endl;
		//cout << "Tag to be checked is " << TAG << endl;
		for (int i=0;i<W.size();i++){
			if (!(W[i]->v)){								//Compulsory MISS
				//cout << "Empty way is found" << endl;
				W[i]->v = 1;
				W[i]->tag = TAG;
				PTW[TAG] = W[i];
				Add(H, TAG, pri, NTP, &number_of_addresses);
				pri++;
				return false;
			}
			else{
				if (W[i]->tag == TAG){							//HIT
					//cout << "Tag matches with index " << i << endl;
					Increasekey(H, NTP, NTP[TAG], pri, number_of_addresses);
					pri++;
					return true;
				}
				else{
					//cout << "The tag " << W[i]->tag << " is found" << endl;
				}
			}
		}											//MISS
		//cout << "Tag did not match and set was full" << endl;
		string t = Deletemin(H, NTP, &number_of_addresses);
		Add(H, TAG, pri, NTP, &number_of_addresses);
		pri++;
		PTW[t]->tag = TAG;
		PTW[TAG] = PTW[t];
		PTW[t] = NULL;
		/*for (int i=0;i<W.size();i++){
			if (W[i]->tag == t)
				W[i]->tag = TAG;
		}*/
		return false;
	}
};	

map<char,int> m = {{'0',0},{'1',1},{'2',2},{'3',3},{'4',4},{'5',5},{'6',6},{'7',7},{'8',8},{'9',9},{'a',10},{'b',11},{'c',12},{'d',13},{'e',14},{'f',15}};

long long int power(int num, int exp){
	if (exp==0)
		return 1;
	else if (exp%2)
		return num*power(num*num,exp/2);
	else
		return power(num*num, exp/2);
}

int log(int num){
	int c=-1;
	while (num){
		num = num/2;
		c++;
	}
	return c;
}

long long int hex_to_int(string n, long long int ans=0, long long int c=0){
	if (!n.size())
		return ans;
	else
		return hex_to_int(n.substr(0,n.size()-1),ans+(power(16,c)*(m[n[n.size()-1]])),c+1);
}

long long int bin_to_int(string n, long long int ans=0,int c=0){ //converts binary string to integer
    if (!n.size())
        return ans;
    else
        return bin_to_int(n.substr(0,n.size()-1),ans+(power(2,c)*(m[n[n.size()-1]])),c+1);
}

string b(long long int n){
	if (n==0)
		return "0";
	else if (n==1)
		return "1";
	else{
		if (n%2)
			return b(n/2)  + "1";
		else
			return b(n/2) + "0";
	}
}
string int_to_bin(long long int n, int size){ //converts integer to binary string
    string ans = b(n);
    string temp;
    temp.assign(size-ans.size(),'0');
    return temp + ans;
}

void free_cache(vector<Set*> &X, int n_ways){
	int n = X.size();
	for (int i=0;i<n;i++){
		Set* temps = X[i];
		for (int i=0;i<n_ways;i++){
			free(temps->W[i]);
			free(temps->H[i]);
		}
		free(temps);
	}
}
	

void run_cache(int c_size, int b_size, int n_ways, vector<float> &X, string filename){
	int address_size = 4;
	int cache_size = c_size * 1024; //size in bytes
	int addresses_per_block = (b_size/address_size);
	//cout << addresses_per_block << endl;
	int number_of_sets = cache_size/(b_size * n_ways);
	//cout << number_of_sets << endl;
	vector<Set*> Cache(number_of_sets);
	//cout << number_of_sets << endl;
	int index = log(number_of_sets);
	int byte_offset = log(b_size);
	int tag = 32 - index - byte_offset;
	for (int i=0;i<number_of_sets;i++)
		Cache[i] = new Set(n_ways, int_to_bin(i, index));
	string cmd, address, data;
	float miss=0, hits=0, total=0, hans, mans, rans;
	ifstream file(filename);
	while (getline(file,address)){
		//cin >> cmd;
		//if (cmd !="l" && cmd!="s")
			//break;
	//else{
		//cin >> address >> data;
		//cout << address << " is fetched" << endl;
		address = address.substr(4, 8);
		//cout << address << endl;
		long long int loc = hex_to_int(address);
		//cout << "location is " << loc << endl;
		address = int_to_bin(loc, 32);
		string TAG = address.substr(0,tag);
		string INDEX = address.substr(tag,index);
		string BYTE_OFFSET = address.substr(tag+index, byte_offset);
		loc = bin_to_int(INDEX);
		//cout << "Location is " << loc << endl;
		if (Cache[loc]->check(TAG)){
			hits++;
			//cout << "HIT" << endl;
		}
		else{
			miss++;
			//cout << "MISS" << endl;
		}
		total++;
		//cout << total << endl;
	//}
	}
	file.close();
	X.push_back(hits);
	X.push_back(miss);
	hans = (hits/total) * 100;
	mans = (miss/total) * 100;
	rans = hits/miss;
	X.push_back(hans);
	X.push_back(mans);
	X.push_back(rans);
	cout << "Number of hits: " << hits << endl;
	cout << "Number of misses: " << miss << endl;
	cout<< hans << " percentage hit rate for " << c_size <<" kB Cache with " << n_ways << " Ways and each block of size " <<b_size <<endl;
	cout<< mans << " percentage miss rate for " << c_size <<" kB Cache with " << n_ways << " Ways and each block of size "<< b_size<<endl;
	cout << "Hits per miss ratio for this cache is " << rans << endl; 
	cout << endl;
	free_cache(Cache, n_ways);
}

void question_a(){
	for (int i=0;i<5;i++){
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		string tname = "\e[1mFor the trace " + name[i] + "\e[0m";
		cout << fmt::format("|{:^97}|\n", tname);
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		vector<float> read;
		string fname = name[i] + ".trace";
		run_cache(1024, 4, 4, read, fname);
		readings[name[i]].push_back(read);
	}
	cout << "+-----------------------------------------------------------------------------------------+" << endl;
	string S = "\e[1mFor a 4 Way Cache of Size 1024kB and Block Size 4 bytes\e[0m";
	cout << fmt::format("|{:^97}|\n",S);
	cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;
	cout << "|  \e[1mTrace Name\e[0m  |     \e[1mHits\e[0m     |    \e[1mMisses\e[0m    |   \e[1mHit Rate\e[0m   |  \e[1mMiss Rate\e[0m   |   \e[1mHit/Miss\e[0m   |" << endl;
	cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
	for (int j=0;j<5;j++){
		cout << "|";
		cout << fmt::format("{:^14}|", name[j]);
		for (int k=0; k<5; k++){
			cout << fmt::format("{:^14}|", readings[name[j]][0][k]);
		}
		cout << endl;
		cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
	}
	cout << endl;
}


void question_b(){
	plt::figure_size(1920,1080);
	plt::title("Miss Rate vs Cache Size");
	plt::xlabel("Cache Size");
	plt::ylabel("Miss Rate %");
	plt::axis("on");
	vector<int> X = {128,256,512,1024,2048,4096};	//6
	for (int i=0;i<5;i++){
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		string tname = "\e[1mFor the trace " + name[i] + "\e[0m";
		cout << fmt::format("|{:^97}|\n", tname);
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		vector<float> Y;
		string fname = name[i] + ".trace"; 
		int s = 128;
		while (s<=4096){
			vector<float> read;
			run_cache(s, 4, 4, read, fname);
			readings[name[i]].push_back(read);
			Y.push_back(read[3]);
			s = s*2;
		}
		plt::plot(X, Y, colour[i], {{"label", name[i]}});
		plt::legend();
		cout << endl;
	}
	plt::savefig("Question_b.png");
	for (int i=0; i<6;i++){
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		string S = "\e[1mFor a 4 Way Cache of Size " + to_string(X[i]) + "kB and Block Size 4 bytes\e[0m";
		cout << fmt::format("|{:^97}|\n",S);
		cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;
		cout << "|  \e[1mTrace Name\e[0m  |     \e[1mHits\e[0m     |    \e[1mMisses\e[0m    |   \e[1mHit Rate\e[0m   |  \e[1mMiss Rate\e[0m   |   \e[1mHit/Miss\e[0m   |" << endl;
		cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
		for (int j=0;j<5;j++){
			cout << "|";
			cout << fmt::format("{:^14}|", name[j]);
			for (int k=0; k<5; k++){
				cout << fmt::format("{:^14}|", readings[name[j]][i][k]);
			}
			cout << endl;
			cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
		}
		cout << endl;
	}
	plt::show();
	return;
}

void question_c(){
	plt::figure_size(1920,1080);
	plt::title("Miss Rate vs Block Size");
	plt::xlabel("Block Size");
	plt::ylabel("Miss Rate %");
	plt::axis("on");
	vector<int> X = {1,2,4,8,16,32,64,128};	//8
	for (int i=0;i<5;i++){
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		string tname = "\e[1mFor the trace " + name[i] + "\e[0m";
		cout << fmt::format("|{:^97}|\n", tname);
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		vector<float> Y;
		string fname = name[i] + ".trace"; 
		int b = 1;
		while (b<=128){
			vector<float> read;
			run_cache(1024, b, 4, read, fname);
			readings[name[i]].push_back(read);
			Y.push_back(read[3]);
			b = b*2;
		}
		plt::plot(X, Y, colour[i], {{"label", name[i]}});
		plt::legend();
		cout << endl;
	}
	plt::savefig("Question_c.png");
	for (int i=0; i<8;i++){
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		string S = "\e[1mFor a 4 Way Cache of Size 1024 kB and Block Size " + to_string(X[i]) + " Bytes\e[0m";
		cout << fmt::format("|{:^97}|\n",S);
		cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;
		cout << "|  \e[1mTrace Name\e[0m  |     \e[1mHits\e[0m     |    \e[1mMisses\e[0m    |   \e[1mHit Rate\e[0m   |  \e[1mMiss Rate\e[0m   |   \e[1mHit/Miss\e[0m   |" << endl;
		cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
		for (int j=0;j<5;j++){
			cout << "|";
			cout << fmt::format("{:^14}|", name[j]);
			for (int k=0; k<5; k++){
				cout << fmt::format("{:^14}|", readings[name[j]][i][k]);
			}
			cout << endl;
			cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
		}
		cout << endl;
	}
	plt::show();
	return;
}

void question_d(){
	plt::figure_size(1920,1080);
	plt::title("Hit Rate vs Associativity");
	plt::xlabel("Number of Ways");
	plt::ylabel("Hit Rate %");
	plt::axis("on");
	vector<int> X = {1,2,4,8,16,32,64};
	for (int i=0;i<5;i++){	//7
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		string tname = "\e[1mFor the trace " + name[i] + "\e[0m";
		cout << fmt::format("|{:^97}|\n", tname);
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		vector<float> Y;
		string fname = name[i] + ".trace";
		int w=1;
		while (w<=64){
			vector<float> read;
			run_cache(1024, 4, w, read, fname);
			readings[name[i]].push_back(read);
			Y.push_back(read[2]);
			w = w*2;
		}
		plt::plot(X, Y, colour[i], {{"label", name[i]}});
		plt::legend();
		cout << endl;
	}
	plt::savefig("Question_d.png");
	for (int i=0; i<7;i++){
		cout << "+-----------------------------------------------------------------------------------------+" << endl;
		string S = "\e[1mFor a " + to_string(X[i]) + " Way Cache of Size 1024 kB and Block Size 4 Bytes\e[0m";
		cout << fmt::format("|{:^97}|\n",S);
		cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;
		cout << "|  \e[1mTrace Name\e[0m  |     \e[1mHits\e[0m     |    \e[1mMisses\e[0m    |   \e[1mHit Rate\e[0m   |  \e[1mMiss Rate\e[0m   |   \e[1mHit/Miss\e[0m   |" << endl;
		cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
		for (int j=0;j<5;j++){
			cout << "|";
			cout << fmt::format("{:^14}|", name[j]);
			for (int k=0; k<5; k++){
				cout << fmt::format("{:^14}|", readings[name[j]][i][k]);
			}
			cout << endl;
			cout << "+--------------+--------------+--------------+--------------+--------------+--------------+" << endl;		
		}
		cout << endl;
	}
	plt::show();
	return;
	
}

int main(){
	cout << setprecision(7);
	char temp;								//Code for assignment questions
	cout << "Enter question (a/b/c/d): ";
	cin >> temp;
	if (temp=='a')
		question_a();
	else if (temp=='b')
		question_b();
	else if (temp=='c')
		question_c();
	else if (temp=='d')
		question_d();							//assignment questions till here
	/*vector<float> save;							//Code for any general case
	int s,b,w;
	string n;
	cout << "Enter size of cache: ";
	cin >> s;
	cout << "Enter block size: ";
	cin >> b;
	cout << "Enter nunber of ways in cache: ";
	cin >> w;
	cout << "Enter name of trace (gcc/gzip/mcf/swim/twolf): ";
	cin >> n;
	n = n + ".trace";
	cout << endl;
	cout << "+-----------------------------------------------------------------------------------------+" << endl;
	string S = "\e[1mFor a " + to_string(w) + " Way Cache of Size " + to_string(s) + " kB and Block Size " + to_string(b) + " Bytes\e[0m";
	cout << fmt::format("|{:^97}|\n",S);
	cout << "+-----------------------------------------------------------------------------------------+" << endl;
	string tname = "\e[1mFor " + n + "\e[0m";
	cout << fmt::format("|{:^97}|\n", tname);
	cout << "+-----------------------------------------------------------------------------------------+" << endl;
	run_cache(s, b, w, save, n);*/
	return 0;
}
